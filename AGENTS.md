# AGENTS.md — Miquel CV (LaTeX)

## Layout

| Path | Purpose |
|---|---|
| `cv-base/cv_en.tex` | Base CV, English: one column, two pages. The Spanish one is not rebuilt yet. |
| `cv-base/miquelcv.cls` | The class. One copy; every CV loads this one. |
| `cv-base/writing-guide.md` | How every line is worded. Read it before writing or changing any CV text; it wins over any general writing skill. |
| `cv-base/bank_en.tex` | Swap bank: other headlines, summaries, bullets and projects, plus the tailoring rules. Not compiled. |
| `applications/<name>/` | One folder per application: `cv_en.tex`, its PDF, `job-ad.md`. |
| `cv_en.pdf`, `cv_es.pdf` (root) | Published PDFs. The portfolio site downloads them from `main` by this exact path: do not move or rename them. Still the old one-page version. |
| `cv-old/` | Old two-column sources (`cv_en.tex`, `cv_es.tex`, their class), the broken `Makefile` and `cv-latex.tar.gz`. Kept until the Spanish version is rebuilt. |
| `Miquel.png` | Profile photo, not used in the CV. |

## Build

Run from inside the folder of the `.tex` file, twice (the timeline needs two passes):

```sh
cd cv-base && lualatex cv_en.tex && lualatex cv_en.tex
cd applications/<name> && lualatex cv_en.tex && lualatex cv_en.tex
```

- An application file starts with `\makeatletter\def\input@path{{../../cv-base/}}\makeatother`.
  It finds the class by relative path, so building from another folder fails.
- pdfLaTeX also works.
- Clean up with `rm *.aux *.log *.out`. PDFs are tracked: `*.pdf` is not ignored.

## New application

The steps are at the top of `cv-base/bank_en.tex`. Edit only the blocks marked `SWAP`.
Job titles, employers, dates, degree names and numbers never change.

## Class

- `\cventry{date}{location}{dot-color}{title}{company}{description}`: `dotgreen` for the
  current job, `dotgray` for past ones. Location and company may be empty.
- `\cvproject{name}{context}{description}`, `\cvsection{Title}`, `\skillrow{Label}{items}`,
  `\techstack{\techchip{..}}`, and the `cvlist` environment.
- `\cvlink{\faLinkedin}{LinkedIn}{url}{handle}`: header link with an icon. People see icon and
  handle; the full URL is the link target.
- `\newtimeline` before a group of `\cventry`, `\drawtimelinelines` after it. A timeline must
  stay on one page.

## Why the layout is what it is

Each point fixes a text-extraction failure that was measured. Keep them.

- One column: every text reader gets the order a person does. Two columns never passed the
  layout-mode readers.
- No hyphenation, no f-ligatures, fonts with ToUnicode maps, tightly spaced chips, dates on
  the title line.
- Icons only through `\cvlink`: it gives each icon a text label (`ActualText`), so a reader gets
  "LinkedIn: handle" or the icon's name, never a junk character. A bare icon glyph is not allowed.
- Latin Modern stays: IBM Plex Sans under LuaLaTeX broke pypdf extraction.

## Stale

`.opencode/skills/cv-layout/SKILL.md` and `.portfolio.yaml` still describe the old two-column layout.
