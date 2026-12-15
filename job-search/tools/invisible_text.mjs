#!/usr/bin/env node
// List the text on a rendered job ad that a person cannot see: text whose colour barely differs
// from the background under it, text under 5px, text under 15% cumulative opacity, and text in
// boxes that are not displayed, collapsed, clipped away or placed off screen.
// Headless Chrome renders the page; nothing is installed. The approach follows the agent-artifacts
// capture script, but Chrome opens the page itself, so no Page.navigate call is needed.
//
// usage: node invisible_text.mjs <url | saved .html file> [--text]
// Prints JSON {source, invisible: [{text, reason, furniture}]}; with --text, one text per line,
// ready for `python3 tools/posting_guard.py --text`. `furniture` marks screen-reader labels of
// buttons, links and icons under 4 words: callers drop them unless the guard finds bait in them.
// Exit 0 when the page was read, 1 when it could not be.
import { spawn } from "node:child_process"
import { once } from "node:events"
import { accessSync, constants, existsSync, mkdtempSync, rmSync } from "node:fs"
import { tmpdir } from "node:os"
import { delimiter, join, resolve } from "node:path"
import { pathToFileURL } from "node:url"

const CHROME_NAMES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"]
const TIMEOUT_MS = 30_000
const SETTLE_MS = 1_500 // scripts that build the ad after the load event
const STOP_GRACE_MS = 5_000

// Runs inside the page. Thresholds from the owner's trap rule: contrast 1.5, 5px, opacity 0.15.
const PAGE_SCAN = `(() => {
  const MIN_CONTRAST = 1.5, MIN_FONT_PX = 5, MIN_OPACITY = 0.15
  const FURNITURE = "a,button,label,summary,select,option,svg,i,[role=button],[role=link],[role=menuitem],[role=tab]"
  const rgba = (value) => {
    const m = /^rgba?\\(([^)]+)\\)$/.exec(value)
    if (!m) return null
    const [r, g, b, a = 1] = m[1].split(/[\\s,\\/]+/).filter(Boolean).map(Number)
    return { r, g, b, a }
  }
  const over = (top, under) => ({
    r: top.r * top.a + under.r * (1 - top.a), g: top.g * top.a + under.g * (1 - top.a),
    b: top.b * top.a + under.b * (1 - top.a), a: 1,
  })
  const luminance = ({ r, g, b }) => {
    const linear = (v) => (v /= 255) <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * linear(r) + 0.7152 * linear(g) + 0.0722 * linear(b)
  }
  const contrast = (a, b) => {
    const [light, dark] = [luminance(a), luminance(b)].sort((x, y) => y - x)
    return (light + 0.05) / (dark + 0.05)
  }
  // The colour under the element, or null when an image or gradient sits under it (contrast unknown).
  const backdrop = (el) => {
    const layers = []
    for (let node = el; node; node = node.parentElement) {
      const style = getComputedStyle(node)
      if (style.backgroundImage !== "none") return null
      const color = rgba(style.backgroundColor)
      if (color && color.a > 0) {
        layers.push(color)
        if (color.a >= 1) break
      }
    }
    return layers.reverse().reduce((under, top) => over(top, under), { r: 255, g: 255, b: 255, a: 1 })
  }
  const opacity = (el) => {
    let value = 1
    for (let node = el; node; node = node.parentElement) value *= Number(getComputedStyle(node).opacity)
    return value
  }
  const clippedAway = (rect, el) => {
    for (let node = el; node && node !== document.documentElement; node = node.parentElement) {
      const style = getComputedStyle(node)
      if (/inset\\(\\s*(?:5\\d|[6-9]\\d|100)(?:\\.\\d+)?%/.test(style.clipPath)) return true
      if (style.overflow === "visible" && style.clip === "auto") continue
      const box = node.getBoundingClientRect()
      const width = Math.min(rect.right, box.right) - Math.max(rect.left, box.left)
      const height = Math.min(rect.bottom, box.bottom) - Math.max(rect.top, box.top)
      if (width < 2 || height < 2) return true
    }
    return false
  }
  const block = (el) => {
    for (let node = el; node; node = node.parentElement) {
      const display = getComputedStyle(node).display
      if (!display.startsWith("inline") && display !== "contents") return node
    }
    return el
  }
  const reasonFor = (node, el) => {
    if (!el.checkVisibility({ visibilityProperty: true, contentVisibilityAuto: true })) return "not displayed"
    const style = getComputedStyle(el)
    if (parseFloat(style.fontSize) < MIN_FONT_PX) return "font under 5px"
    if (opacity(el) < MIN_OPACITY) return "opacity under 0.15"
    const range = document.createRange()
    range.selectNodeContents(node)
    const rects = [...range.getClientRects()].filter((r) => r.width >= 1 && r.height >= 1)
    if (!rects.length) return "collapsed box"
    const page = document.documentElement
    const outside = (r) => r.right <= 0 || r.bottom <= 0 || r.left >= page.scrollWidth || r.top >= page.scrollHeight
    if (rects.every(outside)) return "off screen"
    if (rects.every((r) => clippedAway(r, el))) return "clipped"
    const color = rgba(style.color)
    const under = backdrop(el)
    if (color && under && contrast(over(color, under), under) < MIN_CONTRAST) return "same colour as the background"
    return ""
  }
  const groups = new Map()
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT)
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    const el = node.parentElement
    const text = node.textContent.replace(/\\s+/g, " ").trim()
    if (!el || !text || el.closest("script,style,noscript,template,head")) continue
    const reason = reasonFor(node, el)
    if (!reason) continue
    const key = block(el)
    const group = groups.get(key) ?? groups.set(key, { parts: [], reason, el }).get(key)
    group.parts.push(text)
  }
  return [...groups.values()].map(({ parts, reason, el }) => {
    const text = parts.join(" ")
    const furniture = text.split(" ").length < 4 && (reason === "clipped" || !!el.closest(FURNITURE))
    return { text, reason, furniture }
  })
})()`

async function withTimeout(promise, milliseconds, message) {
  let timer
  const timeout = new Promise((_, reject) => {
    timer = setTimeout(() => reject(new Error(message)), milliseconds)
  })
  try {
    return await Promise.race([promise, timeout])
  } finally {
    clearTimeout(timer)
  }
}

function findChrome() {
  if (process.env.CHROME_PATH) return process.env.CHROME_PATH
  for (const directory of (process.env.PATH ?? "").split(delimiter)) {
    for (const name of CHROME_NAMES) {
      try {
        accessSync(join(directory, name), constants.X_OK)
        return join(directory, name)
      } catch {
        // Not here; try the next one.
      }
    }
  }
  throw new Error("Chrome not found; install it or set CHROME_PATH")
}

// Chrome opens the page as its first tab and prints the DevTools endpoint on stderr.
function launchChrome(url, profile) {
  const args = [
    "--headless=new", "--remote-debugging-port=0", `--user-data-dir=${profile}`, "--window-size=1280,900",
    "--no-first-run", "--no-default-browser-check", "--hide-scrollbars", url,
  ]
  // Its own process group lets cleanup stop Chrome's helper processes too.
  const chrome = spawn(findChrome(), args, { detached: true, stdio: ["ignore", "ignore", "pipe"] })
  const endpoint = new Promise((resolveEndpoint, reject) => {
    let log = ""
    chrome.stderr.on("data", (chunk) => {
      log += chunk
      const match = log.match(/DevTools listening on (ws:\/\/\S+)/)
      if (match) resolveEndpoint(match[1])
    })
    chrome.on("error", reject)
    chrome.on("exit", (code, signal) => reject(new Error(`Chrome exited (${code ?? signal}) before it was ready`)))
  })
  return { chrome, endpoint }
}

async function stopChrome(chrome) {
  if (chrome.pid === undefined || chrome.exitCode !== null || chrome.signalCode !== null) return
  const exited = once(chrome, "exit")
  const signal = (name) => {
    try {
      process.kill(-chrome.pid, name)
    } catch (error) {
      if (error.code !== "ESRCH") throw error // ESRCH: already gone
    }
  }
  signal("SIGTERM")
  const forceKill = setTimeout(signal, STOP_GRACE_MS, "SIGKILL")
  try {
    await exited
  } finally {
    clearTimeout(forceKill)
  }
}

async function connect(endpoint) {
  const socket = new WebSocket(endpoint)
  await withTimeout(once(socket, "open"), TIMEOUT_MS, "Chrome DevTools did not accept the connection")
  let lastId = 0
  const pending = new Map()
  socket.addEventListener("message", ({ data }) => {
    const message = JSON.parse(data)
    const call = pending.get(message.id)
    if (!call) return
    pending.delete(message.id)
    if (message.error) call.reject(new Error(message.error.message))
    else call.resolveCall(message.result)
  })
  const send = (method, params = {}, sessionId = undefined) => {
    lastId += 1
    const id = lastId
    const reply = new Promise((resolveCall, reject) => {
      pending.set(id, { resolveCall, reject })
      socket.send(JSON.stringify({ id, method, params, sessionId }))
    })
    return withTimeout(reply, TIMEOUT_MS, `Chrome did not answer ${method}`)
  }
  return { send, close: () => socket.close() }
}

async function evaluate(send, sessionId, expression) {
  const { result, exceptionDetails } = await send("Runtime.evaluate", { expression, returnByValue: true }, sessionId)
  if (exceptionDetails) throw new Error(`page script failed: ${exceptionDetails.text}`)
  return result.value
}

async function readPage(url) {
  const work = mkdtempSync(join(tmpdir(), "invisible-text-"))
  let chrome
  let cdp
  try {
    const launched = launchChrome(url, join(work, "profile"))
    chrome = launched.chrome
    cdp = await connect(await withTimeout(launched.endpoint, TIMEOUT_MS, "Chrome did not start in time"))
    const { targetInfos } = await cdp.send("Target.getTargets")
    const page = targetInfos.find((target) => target.type === "page")
    if (!page) throw new Error("Chrome opened no page")
    const { sessionId } = await cdp.send("Target.attachToTarget", { targetId: page.targetId, flatten: true })
    const deadline = Date.now() + TIMEOUT_MS
    while ((await evaluate(cdp.send, sessionId, "document.readyState")) !== "complete") {
      if (Date.now() > deadline) throw new Error(`${url} did not finish loading`)
      await new Promise((wait) => setTimeout(wait, 250))
    }
    await new Promise((wait) => setTimeout(wait, SETTLE_MS))
    return await evaluate(cdp.send, sessionId, PAGE_SCAN)
  } finally {
    cdp?.close()
    try {
      if (chrome) await stopChrome(chrome)
    } finally {
      rmSync(work, { recursive: true, force: true, maxRetries: 5 })
    }
  }
}

async function main() {
  const args = process.argv.slice(2)
  const asText = args.includes("--text")
  const sources = args.filter((arg) => arg !== "--text")
  if (sources.length !== 1) throw new Error("usage: node invisible_text.mjs <url | saved .html file> [--text]")
  const [source] = sources
  let url = source
  if (!/^https?:\/\//i.test(source)) {
    if (!existsSync(source)) throw new Error(`not a URL and not a file: ${source}`)
    url = pathToFileURL(resolve(source)).href
  }
  const invisible = await readPage(url)
  if (asText) console.log([...new Set(invisible.map((item) => item.text))].join("\n"))
  else console.log(JSON.stringify({ source, invisible }, null, 2))
}

try {
  await main()
} catch (error) {
  console.error(`invisible_text: ${error.message || "failed"}`)
  process.exitCode = 1
}
