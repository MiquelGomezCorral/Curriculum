# Search Queries for Job Scraper

<!-- SETUP: Customize these queries based on your skills, target roles, and location -->

## Installed portal CLIs (primary for `/scrape`)

`/scrape` discovers every portal skill under `.agents/skills/*/SKILL.md` and runs its CLI first. None ship with AI Job Search: copy the ones for your market from [community-portals](https://github.com/ai-job-search-dev/community-portals) (e.g. `linkedin-search`, `freehire-search` under `portals/global/`), or build one with `/add-portal`. You do **not** need a matching `site:` line below for those CLIs to run.

The `site:` query templates in this file are the **WebSearch fallback** — for portals without a CLI, company career pages, or when a CLI fails.

**Installed in this checkout:** connectors are being installed now, so the installed portals are whatever `.agents/skills/` holds when `/scrape` runs; read that folder rather than this line. Candidate community portals for his markets, to copy with the prompt in `/setup` Section 9 after reading their code: `global/linkedin-search`, `global/freehire-search`, `dk/jobindex-search`, `dk/thehub-search`, `dk/jobbank-search`, `de/arbeitnow-search`, `de/arbeitsagentur-search`. No community portal exists yet for Spain, Belgium, Austria, the Netherlands, Ireland, Sweden, Norway, the United Kingdom or Luxembourg; Finland was not checked. `/add-portal` builds one.

**Language scope:** write every query category in every language listed in your CLAUDE.md Languages table (typically 1-2, sometimes more). A posting requiring a language you have *not* declared, as a job condition, is excluded before scoring; a posting requiring a *higher level* than you declared in a language you *do* work in is flagged for your own judgment, not excluded — see `04-job-evaluation.md`'s Language Gate, the single source of truth for this rule. Translate each category's keywords rather than machine-translating word-for-word (e.g. "Frontend Developer" -> "Desarrollador Frontend", not a literal word-for-word translation) if you work in more than one language.

**His languages:** Spanish, Valencian (Catalan) and English. For Spain, search the English titles and the Spanish variants listed under each priority (Spanish postings often keep the English title). Valencian titles are rare in tech postings, so they get no separate queries. Abroad, search English titles only, which favours English-language postings.

**Location stages (search in this order):** 1. Valencia. 2. Remote from Spain (any employer). 3. Rest of Spain. 4. Belgium. 5. Austria. 6. Netherlands. 7. Denmark. 8. Ireland. 9. Finland. 10. Sweden. 11. Norway. 12. United Kingdom. 13. Germany. 14. Luxembourg. Search on-site, hybrid and remote postings at every stage.

**Not queried (not targeted or deal-breakers):** internships, summer jobs and student positions ("becario", "prácticas", "Werkstudent", "Praktikum"), PhD positions, graduate programmes, freelance and fixed-term roles, and Vidext. Rules for what still gets ranked are in `04-job-evaluation.md`.

## Search Sites

Every board below is `unverified`: named from memory, to be checked before use.

Primary (your market's job boards - scaffold one with `/add-portal`):
- **linkedin.com/jobs** - LinkedIn job listings in every market (filter: Valencia, then Spain, then each country in stage order; remote filter on); also covered by the community `linkedin-search` CLI once installed. `unverified`
- **Spain:** infojobs.net, tecnoempleo.com, es.indeed.com. `unverified`
- **Belgium:** stepstone.be, jobat.be, vdab.be. `unverified`
- **Austria:** karriere.at, stepstone.at. `unverified`
- **Netherlands:** nationalevacaturebank.nl, nl.indeed.com. `unverified`
- **Denmark:** jobindex.dk, thehub.io, jobbank.dk (community portals exist for all three). `unverified`
- **Ireland:** irishjobs.ie, jobs.ie. `unverified`
- **Finland:** duunitori.fi. `unverified`
- **Sweden:** arbetsformedlingen.se (Platsbanken). `unverified`
- **Norway:** finn.no (jobs). `unverified`
- **United Kingdom:** reed.co.uk, totaljobs.com. `unverified`
- **Germany:** stepstone.de, arbeitnow.com, arbeitsagentur.de (community portals exist for the last two). `unverified`
- **Luxembourg:** jobs.lu, moovijob.com. `unverified`

Secondary (company career pages via Google):
- Direct Google searches with `site:` filters for known target companies
- The company catalogue lives beside this file in `companies-<market>.md`, one file per market, and the job boards and hiring platforms in `sources.md`. `/scrape` reads them for the careers-page searches.
- `companies-rejected.md` beside this file lists the companies already looked at and left out, with the reason. Check it before researching a company, and add every company a pass leaves out. Only the status `rejected by owner` drops a company's postings (`04-job-evaluation.md`).

## Query Categories

Queries are grouped by priority. Write **each category in every language from your Languages table** (see Language scope above). Combine each query with your location terms (e.g. your city, region, or metro area) where the site supports it.

Each priority has two kinds of block. **Plain terms** blocks are what the portal CLIs consume: one term per line, one CLI call per term, no `OR`, no `site:` prefix, and no location (the CLI's location flag, or the city in `--query` where that portal's SKILL.md says so, carries it). Quote a multi-word phrase only if the portal's `Query syntax:` line says quoting is honoured. **WebSearch-only** blocks are Google syntax (`site:`, quotes, `OR`) for the fallback path and are never passed to a CLI.

**Organize by function, not job title.** The same underlying work carries different titles across companies and markets (a "Data Scientist" role at one employer may be posted as "Insights Analyst" or "Data Consultant" at another). Name each priority category after the function it covers, and list several plausible job titles as query variants within that category rather than betting an entire priority tier on one exact title string.

### Priority 1: Model building in computer vision and deep learning

His strongest and most wanted direction: designing, training and evaluating models, computer vision first, in industry or in research labs.

#### Plain terms (portal CLIs)

```
Machine Learning Engineer
Computer Vision Engineer
Deep Learning Engineer
Applied Scientist
Research Engineer
Machine Learning Research Engineer
PyTorch
```

Spanish variants (Spain only):

```
Ingeniero de Machine Learning
Ingeniero de Visión Artificial
Ingeniero de Visión por Computador
Ingeniero de Deep Learning
Ingeniero de Investigación
Investigador en Inteligencia Artificial
```

#### WebSearch-only (`site:` fallback)

```
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Valencia
site:infojobs.net ("Machine Learning" OR "Visión Artificial" OR "Visión por Computador" OR "Deep Learning") Valencia
site:tecnoempleo.com ("Machine Learning" OR "Visión Artificial" OR "Deep Learning") Valencia
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer") remote Spain
site:infojobs.net ("Machine Learning" OR "Visión Artificial" OR "Deep Learning") remoto
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Applied Scientist") Spain
site:linkedin.com/jobs ("Research Engineer" OR "Machine Learning Research Engineer") (Valencia OR Spain)
site:infojobs.net ("Ingeniero de Investigación" OR "Investigador") ("Inteligencia Artificial" OR "Machine Learning" OR "Visión Artificial")
site:linkedin.com/jobs ("Research Engineer" OR "Machine Learning Research Engineer") (Belgium OR Austria OR Netherlands OR Denmark)
site:linkedin.com/jobs ("Research Engineer" OR "Machine Learning Research Engineer") (Ireland OR Finland OR Sweden OR Norway)
site:linkedin.com/jobs ("Research Engineer" OR "Machine Learning Research Engineer") ("United Kingdom" OR Germany OR Luxembourg)
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Belgium
site:stepstone.be ("Machine Learning Engineer" OR "Computer Vision Engineer")
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Austria
site:karriere.at ("Machine Learning Engineer" OR "Computer Vision Engineer")
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Netherlands
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Denmark
site:jobindex.dk ("Machine Learning Engineer" OR "Computer Vision Engineer")
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Ireland
site:irishjobs.ie ("Machine Learning Engineer" OR "Computer Vision Engineer")
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Finland
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Sweden
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Norway
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") "United Kingdom"
site:reed.co.uk ("Machine Learning Engineer" OR "Computer Vision Engineer")
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Germany
site:stepstone.de ("Machine Learning Engineer" OR "Computer Vision Engineer")
site:linkedin.com/jobs ("Machine Learning Engineer" OR "Computer Vision Engineer" OR "Deep Learning Engineer") Luxembourg
site:jobs.lu ("Machine Learning Engineer" OR "Computer Vision Engineer")
```

### Priority 2: Reinforcement learning and metaheuristics; NLP and speech models

His next-rated areas (9 out of 10 each): training agents, metaheuristics, and training or fine-tuning language and speech models. Classical operations research and PDDL-style planning rate 5 and sit in Priority 3.

#### Plain terms (portal CLIs)

```
Reinforcement Learning Engineer
Reinforcement Learning
Metaheuristics
Optimization Engineer
NLP Engineer
Speech Recognition Engineer
```

Spanish variants (Spain only):

```
Aprendizaje por Refuerzo
Metaheurísticas
Ingeniero de Optimización
Ingeniero NLP
Procesamiento del Lenguaje Natural
```

#### WebSearch-only (`site:` fallback)

```
site:linkedin.com/jobs ("Reinforcement Learning" OR "Metaheuristics" OR "Optimization Engineer" OR "NLP Engineer" OR "Speech") Valencia
site:infojobs.net ("Aprendizaje por Refuerzo" OR "Metaheurísticas" OR "Optimización" OR "Procesamiento del Lenguaje Natural" OR "NLP") Valencia
site:linkedin.com/jobs ("Reinforcement Learning" OR "Metaheuristics" OR "NLP Engineer" OR "Speech Recognition") remote Spain
site:linkedin.com/jobs ("Reinforcement Learning" OR "Metaheuristics" OR "NLP Engineer" OR "Speech Recognition") Spain
site:linkedin.com/jobs ("Reinforcement Learning" OR "Optimization Engineer" OR "NLP Engineer" OR "Speech Recognition") (Belgium OR Austria OR Netherlands OR Denmark)
site:linkedin.com/jobs ("Reinforcement Learning" OR "Optimization Engineer" OR "NLP Engineer" OR "Speech Recognition") (Ireland OR Finland OR Sweden OR Norway)
site:linkedin.com/jobs ("Reinforcement Learning" OR "Optimization Engineer" OR "NLP Engineer" OR "Speech Recognition") ("United Kingdom" OR Germany OR Luxembourg)
```

### Priority 3: Data science with modelling, forecasting and time series; operations research

Data scientist roles where the work is modelling, and classical operations research. Tabular and time-series work and classical operations research rate 5 out of 10 for him: worth searching, ranked below the areas above.

#### Plain terms (portal CLIs)

```
Data Scientist
Machine Learning Scientist
Forecasting
Time Series
Operations Research
```

Spanish variants (Spain only):

```
Científico de Datos
Predicción de series temporales
Investigación Operativa
```

#### WebSearch-only (`site:` fallback)

```
site:linkedin.com/jobs ("Data Scientist" OR "Machine Learning Scientist") Valencia
site:infojobs.net ("Científico de Datos" OR "Data Scientist") Valencia
site:tecnoempleo.com ("Data Scientist" OR "Científico de Datos") Valencia
site:linkedin.com/jobs ("Data Scientist" OR "Forecasting" OR "Time Series") remote Spain
site:infojobs.net ("Científico de Datos" OR "Data Scientist" OR "series temporales")
site:linkedin.com/jobs ("Operations Research" OR "Investigación Operativa") (Valencia OR Spain)
site:linkedin.com/jobs ("Data Scientist" OR "Machine Learning Scientist" OR "Forecasting") (Belgium OR Austria OR Netherlands OR Denmark)
site:linkedin.com/jobs ("Data Scientist" OR "Machine Learning Scientist" OR "Forecasting") (Ireland OR Finland OR Sweden OR Norway)
site:linkedin.com/jobs ("Data Scientist" OR "Machine Learning Scientist" OR "Forecasting") ("United Kingdom" OR Germany OR Luxembourg)
```

### Priority 4: Wide net, AI engineer and LLM roles

Kept because nothing is dropped for being LLM work. Model-level LLM work (fine-tuning, training, evaluation) ranks well; prompt-only and agent-building roles stay in the results, ranked last and flagged (tiers in `04-job-evaluation.md`).

#### Plain terms (portal CLIs)

```
AI Engineer
LLM Engineer
Generative AI Engineer
Machine Learning Engineer LLM
```

Spanish variants (Spain only):

```
Ingeniero de Inteligencia Artificial
Ingeniero IA
Ingeniero de IA Generativa
```

#### WebSearch-only (`site:` fallback)

```
site:linkedin.com/jobs ("AI Engineer" OR "LLM Engineer" OR "Generative AI Engineer") Valencia
site:infojobs.net ("Inteligencia Artificial" OR "IA Generativa" OR "LLM") Valencia
site:tecnoempleo.com ("Inteligencia Artificial" OR "LLM") Valencia
site:linkedin.com/jobs ("AI Engineer" OR "LLM Engineer") remote Spain
site:linkedin.com/jobs ("AI Engineer" OR "LLM Engineer" OR "Generative AI Engineer") Spain
site:linkedin.com/jobs ("AI Engineer" OR "LLM Engineer") (Belgium OR Austria OR Netherlands OR Denmark)
site:linkedin.com/jobs ("AI Engineer" OR "LLM Engineer") (Ireland OR Finland OR Sweden OR Norway)
site:linkedin.com/jobs ("AI Engineer" OR "LLM Engineer") ("United Kingdom" OR Germany OR Luxembourg)
```

## Location Filter

He lives in Valencia. Abroad he would be on site for one or two months at most at the start, then work remotely from Valencia. Tiers (the same as `04-job-evaluation.md`, which decides the verdict):
- **Ideal:** Valencia in any mode, or fully remote from Spain for any employer
- **Acceptable:** on-site or hybrid elsewhere in Spain; abroad when the posting is remote-first or allows remote work after onboarding
- **Borderline:** on-site or hybrid abroad in a listed country with no remote option stated. Keep it, flagged "remote to negotiate"
- **Too far:** on-site outside the listed countries
- Listed countries, in his order of preference (breaks ties): Spain, Belgium, Austria, Netherlands, Denmark, Ireland, Finland, Sweden, Norway, United Kingdom, Germany, Luxembourg

## Language Filter

Your working languages and levels are in CLAUDE.md's Languages table. When filtering scraped results, apply `04-job-evaluation.md`'s Language Gate: a posting requiring a language you haven't declared at all is excluded; a posting requiring a higher level than you declared in a language you do work in is not excluded, flag it clearly instead (see `job-scraper/SKILL.md`'s Step 3 "Quick Fit Assessment" for how the flag surfaces in `/scrape` output). Postings simply *written* in a language you don't work in, that don't require it on the job, are fine.

## Date Filter

Only include jobs posted within the last 14 days, matching `/scrape` Step 1b.3: use a supported recency filter or filter the returned publication dates client-side. A future application deadline does not bypass this discovery window; `/rank` handles deadline expiry and urgency separately after discovery. If a posting date cannot be determined, include it but flag as "date unknown".

## Adapting Queries

If the user specifies a focus area, select queries from the matching category and also generate 2-3 custom queries for that focus. For example:
- "/scrape [focus_area]" -> relevant category queries + custom focus-specific queries
