# How to write this CV

Wording rules for every CV in this repo, `cv-base/` and `applications/`. They come from the
owner's corrections on real drafts. Where a general CV guide or an agent's own writing
skill says otherwise, this file wins.

## 1. Voice

Write like the owner's old CV: short, direct, one idea per line, the keyword in bold.

- A line says what was done and, where there is one, the result. It does not explain.
- What the owner tells you in chat is raw material. He explains so you understand the
  work; his wording never goes on the page. Rewrite it as a CV line.
- Plain professional words. No comparison to other products ("NotebookLM-style"), no chat
  phrasing ("an assistant you talk to"), no self-labels ("expert in"), no soft-skill claims.
- No colon that introduces an explanation, no semicolons, no dashes between clauses.
- At most one "that" or "which" per sentence. Clause stacked on clause is the main tell.
- No filler openers: "Before that,", "Now", "Responsible for", "Do its".

| Slop | CV line |
|---|---|
| Developer on the company's main product: a NotebookLM-style app whose interface is an LLM agent that builds units and whole courses on any subject. | Develop the company's core product, an **LLM agent** that generates complete courses and learning units on any topic. |
| Do its harness and prompt engineering: the product runs inside an agent harness that I adapt and tune until the agent does the job reliably. | **Harness and prompt engineering** for that agent, adapting and tuning the harness it runs on until its output is reliable. |
| Automated the day of the B2B account managers: a morning briefing of their meetings, then a summary of every meeting with a chat to ask questions about it. | Automated daily briefings, post-meeting summaries and a per-meeting Q&A chat for the B2B account managers, saving each of them an estimated hour a day. |
| An assistant you talk to: it transcribes the question, looks for the answer in local documents and on the web, and replies aloud. | Transcribes a spoken question, retrieves the answer from local documents and the web, and replies aloud. |

## 2. Summary

- Three to five lines of connected sentences that tell the path: where he started, where
  he moved, what he studied meanwhile. Not facts joined by full stops.
- No scores, no dates, no colon. "Two years in industry" is the only figure.
- The model-training work (Solver AI) weighs at least as much as the LLM work. Never write
  "classic ML"; say machine-learning models and neural networks.
- No academic-record line in an industry summary. It lives in Awards.
- No availability, start date or "working language" sentence.
- An application keeps this summary and changes only the words that name the work. It may
  add one closing sentence that names the two projects nearest the employer's field
  ("My personal and university projects include ...").

## 3. Experience bullets

- One or two lines each. Start with a past-tense verb, or with a bold label when the line
  names a field of work. Present tense only for work still going on.
- One bold term per bullet, two at most: the word a recruiter or a parser searches for.
- Numbers and scores stay in regular weight. A bold figure in the middle of a line shouts.
- Name a metric in full, "F1 score", never a bare "F1". Never rename it to another metric
  ("accuracy", "precision"): an ML reader takes that as a mistake.
- Words any reader follows: "product performance", not "the product's integrations".
- Order inside a bullet: the thing built, who or what it serves, the result. A number goes last.
- Most recent job 4 to 6 bullets, the one before 3 or 4, older ones 1 or 2.
- Do not open three bullets in a row with the same verb.

## 4. Projects

- First sentence: what the project is or does, in words a non-specialist follows.
- Second sentence, when needed: what he did in it (implemented, trained, compared).
- Do not repeat the title in the description.
- Technical names go in the chips, not the sentence. A person skips the chips; a parser
  reads them as plain text. That is how one entry serves both readers.
- A score only where the score is the point (a benchmark, a shared task, a comparison):
  one number, at the end. No score for simulators, tools or demos.
- A project with a public repository ends with its link, `\cvcode{url}`, unless the owner
  chose to leave that one unlinked.
- The base holds every project. An application shows the ones that fit, best fit first,
  and fills the second page: never leave it half empty when a good project is left out.

## 5. Numbers and honesty

- Measured numbers come from the project's own files. The ones left off the page are kept
  in `bank_en.tex`.
- An estimate always carries the word "estimated", and he must be able to explain how he
  got it. The basis for each is in `bank_en.tex`.
- Change the emphasis, never the substance. Test: could he explain the line in an
  interview without saying "well, what I meant was"? If not, soften it or drop it.
- No tool, language or level he could not talk about for two minutes.
- No phone, no language certificate level, no soft-skill list.

## 6. Adapting to an application

Stay close to the base. Change words, not structure.

- May change: the headline, the words of the summary, which bullets show and in what
  order, the keyword a bullet leads with, the skill rows, which projects show.
- Use the ad's exact word when it names the same thing he did ("internal tools", "raw
  data", "Python"). Tools, methods and job titles are copied exactly. The ad's sentences
  and informal words are not: never lift five or more of its words in a row.
- Never changes: section order (Experience, Education, Awards, Skills, Projects, the
  rest), job titles, employers, dates, degree names, grades.
- No entry the base does not have, unless the ad asks for exactly that work. An old,
  unrelated internship adds nothing.
- A small extra section only when the ad asks for it by name.
- To make room, cut by relevance to the ad, not by position: the line that touches none of
  the ad's words goes first.
- A fix that is true for every application goes into the base first.

## 7. Small sections

- Languages: the native ones first, then the rest (Spanish, Valencian, English).
- No certificate level for a language. "Native" or "fluent" is enough.

## 8. Before sending

- Two pages, built twice, no overfull lines.
- The text still extracts in reading order (`pdftotext cv_en.pdf -`).
- Read every bullet against section 1. If it explains, rewrite it.

## 9. Cover letters and application emails

Small and clear: a letter is about 200 words on one page, an email about 170. Same voice as section 1.

- **Open with why I write.** I am looking for my next position, and where I saw the role. Not "I am
  interested in the position".
- **Offer, do not list.** Each paragraph starts from something the company needs, taken from its ad,
  and says how I can help with it. What I did appears only as the reason I can.
- **No employer names.** Say the work ("models built from scratch on clients' industrial data"), not
  where it was done. The CV carries the names.
- **Connect the ideas.** Join cause and result with "so", "because", "but". The gap and what I can do
  today go in one sentence: "I have not worked on a vehicle yet, but today I can take the model work".
  Never a row of separate facts.
- **Say the gap plainly,** once, and claim nothing the application's CV does not back.
- **The email follows the letter:** same opening, one paragraph of offer, the gap, the attachment. It is the
  letter cut down, not a note that only points to it.
- **Files:** the letter is `cover_letter.tex` and the email `email.md`, both in the application's folder.
