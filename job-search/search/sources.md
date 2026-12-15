# Job sources for machine-learning roles in Spain

Checked 2026-12-14. Every count below comes from one real page read that day. "Robots"
means what `robots.txt` says for the agent `Claude-User` (user-initiated reads) and for `*`.

Recommendation key:
- **connector**: public search works, robots allows it, results are worth parsing.
- **web search**: the site blocks or hides its search; find its ads through a search engine.
- **skip**: wrong market, wrong level, or too noisy.

## 1. Job boards

### Spanish general and tech boards

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| InfoJobs (infojobs.net) | `https://www.infojobs.net/jobsearch/search-results/list.xhtml?keyword=machine%20learning&provinceIds=49` (49 = Valencia province). SEO form: `/ofertas-trabajo/valencia-valencia/machine-learning` | yes, server-rendered list | `*` may fetch `/jobsearch/`; only LinkedInBot is blocked there, jobrapido fully blocked | Valencia: "4 ofertas de machine learning en Valencia/València". All Spain: "68 ofertas de machine learning en todas las ubicaciones" | **connector**. The official API needs app registration; not used. |
| Talent.com (es.talent.com) | `https://es.talent.com/jobs?k=machine+learning&l=Valencia&p=N`; ad page `https://es.talent.com/view?id=<id>` | yes | `/jobs` allowed; `/search-jobs/*`, `/api/`, `/redirect*` disallowed | No total shown; 20 ads a page, 2+ pages for Valencia | **connector**, with care: it is an aggregator, rewrites descriptions, and places ads in the wrong city (a "Valencia" ad was Los Barrios, Cádiz; a Hopper "Spain" ad has no Spain opening on Hopper's own board). Always confirm on the company's page. |
| Jooble (es.jooble.org) | `https://es.jooble.org/trabajo-machine-learning/Valencia` | list yes; ad pages show a sign-up prompt | not checked beyond the list path | "Resultados de la búsqueda: 24 ofertas de empleo" (Valencia) | **web search**; aggregator duplicates of InfoJobs and Talent.com. |
| Jobijoba (jobijoba.es) | `https://www.jobijoba.es/query/?what=machine%20learning&where=Valencia&where_type=city&page=N`; category page `/ofertas-empleo/machine+learning-empleos-en-p-provincia-de-valencia` | yes | `Claude-User` allowed on `/query/`; `*` disallowed there | "Filtrar entre 2399 ofertas de empleo" (loose match, much gig spam: Alignerr, Mindrift, Axpe) | **skip**; too noisy. |
| Indeed Spain (es.indeed.com) | `https://es.indeed.com/jobs?q=machine+learning&l=Valencia` | blocked: HTTP 403 to every read | `Claude-User` allowed `/jobs`, disallowed `/viewjob` | none (403) | **web search** |
| LinkedIn Jobs | none usable | needs sign-in for most results | `User-agent: Claude-User` `Disallow: /` | not fetched | **web search**, or the repo's existing `global/linkedin-search` community portal |
| Tecnoempleo (tecnoempleo.com) | none used | unknown | disallows AnthropicBot, Claude, ClaudeBot, Claude-Web, Claude-SearchBot, anthropic-ai | not fetched | **web search** |
| Jobfluent | none used | unknown | disallows `Claude-User` and ClaudeBot | not fetched | **web search** |
| Glassdoor Spain | none used | HTTP 403 | Claude agents allowed only /blog, /About, /empresas; `*` disallows `/search/` | not fetched | **skip** |
| Infoempleo | none used | the fetch tool refuses the domain | disallows `/busqueda_ofertas_resultados.cfm` | not fetched | **web search** |
| ticjob.es | `https://ticjob.es/esp/busqueda?keywords=machine%20learning&location=Valencia` | yes | allowed | no count shown; few, mostly staffing-firm roles | **skip** |
| Manfred (getmanfred.com) | no search URL (single-page app). Offer list in `https://www.getmanfred.com/sitemap-offers.xml`; ad pattern `/ofertas-empleo/{id}/{company}-{title}-{mon}{yy}` | sitemap yes | allows all | 24 active offers in the sitemap, 2-3 ML-related (inverence data scientist, SDG Group AI roles) | **connector** via the sitemap; small but curated tech roles |
| Welcome to the Jungle | none usable | bot challenge; read returned the homepage | `robots.txt` answers 202 with an empty body (challenge) | none | **web search** |
| Jobandtalent | none used | n/a | disallows `/*?*` | n/a | **skip** (blue-collar staffing) |
| englishjobs.es | not tested | unknown | unknown | seen in search results for English-speaking jobs in Valencia | **web search**, untested |
| joinrs | none usable | empty JavaScript shell | not checked | none | **skip** |

### Tech, startup and remote boards with Spain or EU-remote roles

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| Built In (builtin.com) | `https://builtin.com/jobs/eu/spain/valencia/data-analytics/search/machine-learning?page=N` | yes | disallows `/jobs*?search=` (query form); the path form above is allowed | no total; about 4 pages, mostly "Remote Spain" roles (Affirm ML, Grafana, Elastic, Plain Concepts) | **connector** for remote-from-Spain roles |
| WeAreDevelopers | `https://www.wearedevelopers.com/en/jobs?country=ES` (keyword parameter is ignored); markdown variant `/jobs.md?country=ES` | list yes; ad pages answered 403 after a burst of reads | allows all except /admin, /auth | "19,305 jobs" for Spain (all jobs, no ML filter) | **web search**; list is not filterable and ad pages block |
| RemoteOK | `https://remoteok.com/remote-machine-learning-jobs` | yes | allowed for `Claude-User` | "15 results"; listings load by script, not in the HTML; has `/api` | **skip** for Spain (few EU-eligible) |
| We Work Remotely | `https://weworkremotely.com/remote-jobs/search?term=machine+learning` | yes | allowed | about 34 listings, mostly "Anywhere in the World" (Pinterest, Twilio, Reddit) | **web search** for occasional checks |
| Remotive | none | n/a | disallows `/*search=`, `/*query=`, `/api/*` | not fetched | **skip** |
| Freehire (freehire.me, formerly freehire.dev) | `https://freehire.me/jobs?q=machine+learning` (location parameter unknown) | yes | allowed | aggregator showing "141,479 jobs" in total | **connector** already exists as the `global/freehire-search` community portal |
| startup.jobs | none | HTTP 403 (Cloudflare) | allows `Claude-User` | none | **skip** |
| Wellfound | none | not tested | disallows `/search` | none | **web search** |
| Landing.jobs | none | not tested | disallows `/jobs/search` | none | **skip** |
| Get on Board | `https://www.getonbrd.com/jobs/machine-learning-ai` | yes | not checked | "43 jobs", Latin-America focused | **skip** |
| Foorilla (aijobs.net now redirects here) | none | empty shell | `robots.txt` answers 403 | none | **skip** |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A788` (788 = Spain) | yes with a plain HTTP client (the summarising fetch tool got 403) | allows `/jobs/search` | "Search results (662)" for Spain (loose match: the first hit was a timber-flooring project); 6683 without the country filter | **connector**, filter titles locally |
| EURES | `https://europa.eu/eures/portal/jv-se/search?...&locationCodes=es&keywordsEverywhere=machine%20learning` | empty JavaScript shell | eures.europa.eu disallows `/search/` | none | **skip** |
| ValgrAI careers | `https://valgrai.eu/careers/` | yes, loads | not checked | job board for member universities, research groups and companies of the Valencian AI network | **web search** or a monthly manual look |
| VRAIN (UPV) careers | `https://vrain.upv.es/careers/` | yes, loads | not checked | student and pre-doctoral information | monthly manual look |
| ELLIS Alicante jobs | `https://ellisalicante.org/en/jobs/` | yes, loads | not checked | hosts funded positions and ELLIS PhD calls (PhDs rank last for this search) | monthly manual look |
| LABORA (labora.gva.es, regional employment service) | none | n/a | blocks `Claude-User` | not fetched | **skip** |
| administracion.gob.es (public-sector jobs) | none | n/a | disallows `/buscador`, crawl-delay 60 | not fetched | **skip** |

## 2. Hiring platforms (applicant tracking systems)

Each endpoint was called once on 2026-12-14 with a plain GET and no key. "Template" is a
`site:` query for Google or Bing; replace `Spain` with another country or a city.

| Platform | Company job page host | Public data endpoint | Proof (one real request) | `site:` template |
|---|---|---|---|---|
| Greenhouse | `job-boards.greenhouse.io/{slug}`; EU-hosted boards `job-boards.eu.greenhouse.io/{slug}`; older `boards.greenhouse.io/{slug}` | `https://boards-api.greenhouse.io/v1/boards/{slug}/jobs` (add `?content=true` for descriptions). It also serves EU-hosted boards; `boards-api.eu.greenhouse.io` does not resolve. Robots disallows only `/embed/`. | `typeform`: 200, 6 jobs incl. "AI Product Operations Lead" (Spain remote). `brainrocketltd` (EU board): 200, 14 jobs. `dkbcodefactory`: 200, 27 jobs. Unknown slugs (`glovo`, `clarityai`, `factorial`): 404 | `site:job-boards.greenhouse.io OR site:job-boards.eu.greenhouse.io OR site:boards.greenhouse.io ("machine learning" OR "computer vision") Spain` |
| Lever | `jobs.lever.co/{slug}` | `https://api.lever.co/v0/postings/{slug}?mode=json` (robots allows, crawl-delay 1). EU-hosted: `https://api.eu.lever.co/v0/postings/{slug}?mode=json` (robots allows) | `jobandtalent`: 200, 29 postings (fields `text`, `categories.location`, `hostedUrl`). `spotify`: 200, `[]`. `voicemod` on the EU host: 404 (board closed) | `site:jobs.lever.co ("machine learning" OR "computer vision") Spain` |
| Ashby | `jobs.ashbyhq.com/{slug}` (its robots disallows `/api/` on that host) | `https://api.ashbyhq.com/posting-api/job-board/{slug}` (that host's `robots.txt` answers 401) | `multiverse`: 200, 18 jobs. `hopper`: 200, 44 jobs, none in Spain. `deel`: 200, empty list | `site:jobs.ashbyhq.com ("machine learning" OR "computer vision") Spain` |
| Workable | `apply.workable.com/{slug}/`; ad `apply.workable.com/j/{code}` | `https://apply.workable.com/api/v1/widget/accounts/{slug}` (robots: empty Disallow; Content-Signal `ai-input=yes`). The v3 path returned 404. | `visium`: 11 jobs incl. "Staff AI Engineer, València, Spain". `plainconcepts`: 22 jobs, Spain and remote. `languagewire`: 3 jobs. `datamaran`: 0 | `site:apply.workable.com ("machine learning" OR "computer vision") Spain` |
| Personio | `{slug}.jobs.personio.com` or `{slug}.jobs.personio.de` | `https://{slug}.jobs.personio.com/xml` (XML feed) | `ailylabs`: 200 `text/xml`, 6 positions (Barcelona, Madrid, Applied AI). `quibim`: 200, 2 positions (product manager, talent pool) | `site:jobs.personio.com OR site:jobs.personio.de ("machine learning" OR "computer vision") Spain` |
| Teamtailor | `{slug}.teamtailor.com` or a custom domain (page footer shows "powered by Teamtailor") | `{career-site}/jobs.rss`, items carry `tt:city` | `careers.sdggroup.com/jobs.rss`: 100 items incl. AI Architect roles with València among locations. `signicat.teamtailor.com/jobs.rss`: 4 items. `empleo.iti.es/jobs.rss`: 1 item (DevOps, Paterna). `www.mercadonatech.com/jobs.rss`: 3 items | `site:teamtailor.com ("machine learning" OR "computer vision") Spain` (misses custom domains) |
| Recruitee | `{slug}.recruitee.com` | `https://{slug}.recruitee.com/api/offers/` | `transperfect`: 200, 766 offers. `tellent`: 200, `{"offers":[]}`. Unknown slug: 404 | `site:recruitee.com ("machine learning" OR "computer vision") Spain` |
| BambooHR | `{slug}.bamboohr.com/careers` | `https://{slug}.bamboohr.com/careers/list` (JSON) | `wallapop`: 200, `{"meta":{"totalCount":0},"result":[]}`. Unknown slugs answer 302 | `site:bamboohr.com/careers ("machine learning" OR "computer vision") Spain` |
| Breezy HR | `{slug}.breezy.hr` | `https://{slug}.breezy.hr/json` | `breezy`: 200 JSON list | `site:breezy.hr ("machine learning" OR "computer vision") Spain` |
| Workday | `{tenant}.wd{n}.myworkdayjobs.com/{site}` | No GET listing API. Robots allows the site path and lists `/{site}/siteMap.xml`, which holds every open job URL. The JSON search is a POST to `/wday/cxs/...`; not used. | `kaleris` sitemap: 200, 23 job URLs incl. `/job/Valencia/Global-Business-Development-Representative_R-100698`. Amadeus runs `amadeus.wd502.myworkdayjobs.com/jobs` | `site:myworkdayjobs.com ("machine learning" OR "computer vision") Spain` |
| SmartRecruiters | `jobs.smartrecruiters.com/{company}` | A posting API exists, but `api.smartrecruiters.com/robots.txt` allows only LinkedInBot (`User-agent: *` `Disallow: /`) | not called (robots) | `site:jobs.smartrecruiters.com ("machine learning" OR "computer vision") Spain` |
| Factorial (Spanish HR suite) | `{slug}.factorialhr.com`, now redirecting to `{slug}.factorial.com`; ad `/job_posting/{title}-{id}` | No JSON found; the HTML page lists `job_posting` links. Robots allows all. | `idrica`: 3 jobs; its data-scientist-285568 ad says "Esta oferta de trabajo ya no existe" | `site:factorialhr.com OR site:factorial.com "job_posting" ("machine learning" OR "data scientist")` |
| JOIN | `join.com/companies/{slug}` | none checked; robots disallows only `/*/lp/` and the site publishes `llms.txt` and job sitemaps | not called | `site:join.com ("machine learning" OR "computer vision") Spain` |
| Viterbit (Spanish ATS) | custom domain, e.g. `empleo.nunsys.com` | unknown | page loads; no endpoint tested | unknown |
| Bizneo (Spanish ATS) | custom domain, e.g. `empleo.ainia.com` | unknown | page loads; no endpoint tested | unknown |

Note: the agent's own web-search tool did not enforce `site:` (results leaked to other
domains). The templates are meant for Google or Bing, where `site:` works.

## 3. How this file was built

- Date: 2026-12-14. Reads made with a plain HTTP client that checked each site's
  `robots.txt` for `Claude-User` before fetching, plus the summarising fetch tool for
  script-heavy pages. No logins, forms or accounts.
- For each board: opened `robots.txt`, then one search for "machine learning" in Valencia
  (or Spain when no city filter), and read the result count from the page text.
- For each platform: opened a known company's public job page, found the data endpoint,
  checked robots for that host, then made one GET and recorded status, size and job count.
- Searches combined each board or platform name with "machine learning", "computer vision",
  "Valencia" and "Spain", plus the `site:` templates above, and looked up each platform's
  public job-board API documentation to find endpoint paths.
- Blocked or unusable: Indeed (403), LinkedIn, Tecnoempleo, Jobfluent, LABORA (robots),
  Glassdoor (403 and robots), Welcome to the Jungle (bot challenge), startup.jobs (403),
  WeAreDevelopers ad pages (403 after a burst), Foorilla (403), Infoempleo (fetch tool
  refuses the domain), EURES (empty shell), Remotive (robots).
- To repeat: rerun each search URL pattern above and compare counts; call each platform
  endpoint with a known slug; respect crawl-delay (Lever: 1 s) and pause about 1.5 s between
  reads of the same host.

## Belgium

Checked 2026-12-15 with one real search request per board, for the keyword "machine
learning", read with a plain HTTP client that obeys robots.txt. Same columns and
recommendation key as the Spanish boards above. Belgium has three regional public
employment services: VDAB (Flanders, Dutch), Actiris (Brussels, French and Dutch) and Le
Forem (Wallonia, French), plus ADG for the German-speaking community.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| VDAB (vdab.be) | `https://www.vdab.be/vindeenjob/vacatures?trefwoord=machine%20learning` | page loads, but the job list loads only with JavaScript (no ads in the HTML) | allows `Claude-User` | none readable | **web search** |
| Actiris (actiris.brussels) | `https://www.actiris.brussels/fr/citoyens/offres-d-emploi/?keyword=machine%20learning` | page loads; list by JavaScript, captcha marker in the page | no robots.txt (404) | none readable | **web search** |
| Le Forem (leforem.be) | `https://www.leforem.be/recherche-offres/resultat-recherche-offre?query=machine%20learning` (the old `/recherche-offres-emploi/jsp/index.jsp?query=` path redirects here) | empty JavaScript shell | allows | none readable | **web search** |
| ADG (arbeitsamt.be) | homepage only | connection refused | not checked | none | **skip**; German-language region |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| StepStone.be | `https://www.stepstone.be/jobs/machine-learning` | yes, server-rendered list | allows | "624 results" (the count is also in the page's structured data); loose match: Devoteam, Sitemark, Inoopa, a DataCamp freelance ad, ExxonMobil | **connector**, with care: loose matching |
| ictjob.be | `https://www.ictjob.be/en/search-it-jobs?keywords=machine+learning` | yes, server-rendered, 20 ads a page | allows | no total shown; mostly IT and recruiter ads (Kwery, Cegeka, Inetum, argenx, AG Insurance); the page has an RSS marker | **connector**, with care |
| Talent.com (be.talent.com) | `https://be.talent.com/jobs?k=machine+learning&l=Belgium` | yes | allows | 26 mentions of "machine learning", structured data in the page | **connector**, with care: aggregator |
| Jobat (jobat.be) | `https://www.jobat.be/nl/jobs?keyword=machine%20learning` | 403 | allows | none | **web search** |
| Indeed (be.indeed.com) | `https://be.indeed.com/jobs?q=machine+learning&l=Belgium` | 403 | allows | none | **web search** |
| Jooble (be.jooble.org) | `https://be.jooble.org/SearchResult?ukw=machine%20learning` | 403 | disallows `Claude-User` and `*` | none | **skip** |
| Optioncarrière (optioncarriere.be) | `https://www.optioncarriere.be/emploi?s=machine+learning` | Cloudflare check page ("Vérification requise") | allows | none | **web search** |
| LinkedIn | `https://www.linkedin.com/jobs/search/?keywords=machine%20learning&location=Belgium` | not read | disallows `Claude-User` and `*` | none | **web search** |
| Glassdoor (nl.glassdoor.be) | `https://nl.glassdoor.be/Vacature/belgie-machine-learning-vacatures-SRCH_IL.0,6_IN25_KO7,23.htm` | loads, with Cloudflare and captcha markers | allows | "143 vacatures"; loose (the first hit was an ASML assembly job) | **web search** |
| Built In (Belgium) | `https://builtin.com/jobs/eu/belgium/data-analytics/search/machine-learning` | yes | allows | "25 jobs", mostly outside Belgium or internships | **skip** |
| Jobs in Brussels | `https://jobsinbrussels.com/jobs?q=machine+learning` | loads | allows | the keyword is ignored: 100 jobs, none about ML | **skip** |
| EuroBrussels | `https://www.eurobrussels.com/search?q=machine+learning` | 404 | not checked | none | **skip** |
| freehire | `https://freehire.me/jobs?q=machine+learning&country=BE` | loads | allows | the country filter is ignored ("141,637 jobs" worldwide) | **skip** |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A792` (792 = Belgium) | yes with a plain HTTP client | `Disallow: /*?` but `Allow: /jobs`; the longer rule wins, so `/jobs/search` is allowed (Python's robotparser reports it wrongly as blocked) | "Search results (216)"; loose (particle physics and accounting PhDs among the hits) | **connector** |
| Academic Positions | `https://academicpositions.com/jobs/country/belgium?search=machine%20learning` | loads, Cloudflare marker | allows | "186 jobs" (the keyword may be ignored) | **web search** or a monthly manual look |
| KU Leuven jobsite | `https://www.kuleuven.be/personeel/jobsite/en/jobs` | unreachable from this machine (every kuleuven.be host timed out) | not checked | none | **web search** |
| UGent vacancies | `https://www.ugent.be/en/work/vacancies` | 404; the right URL was not found | not checked | none | **web search** |
| imec job opportunities | `https://www.imec-int.com/en/work-at-imec/job-opportunities?search=machine%20learning` | page loads; jobs load only with JavaScript | allows | none readable | **web search** |
| VIB jobs | `https://jobs.vib.be/` | yes, loads | not checked | job list of the VIB research centres | monthly manual look |
| UCLouvain jobs | `https://uclouvain.be/en/university/jobs` | yes, loads | not checked | university job list | monthly manual look |
| UMons jobs | `https://web.umons.ac.be/fr/travailler-a-lumons/` | yes, loads | not checked | lists vacancies in French, including a research engineer in conversational AI | monthly manual look |
| VUB AI Lab job offers | `https://ai.vub.ac.be/job-offers/` | yes, loads | not checked | postdoc and PhD offers in reinforcement learning | monthly manual look |

### Hiring platforms seen at Belgian employers

The public feeds in section 2 work for Belgian employers too: Recruitee
(`https://<slug>.recruitee.com/api/offers/`: polysense, datashift, techwolf, ontoforce,
superlinear, faktionbv1), Greenhouse (inthepocket; summlinkbv and lighthouse on the EU
board), Personio XML (relu, trendminer), Workable (apixa) and Teamtailor RSS
(`https://jobs.ml6.eu/jobs.rss`). Belgian employers also use jobtoolz (icometrix, Sirris),
cvwarehouse (VKI, I-care) and HiBob (CluePoints), which were only read as pages.
`api.ashbyhq.com` is blocked by its robots.txt.

### How this section was built

Built 2026-12-15. One request per board, with a Firefox User-Agent, after checking
robots.txt for `Claude-User` and `*`; counts are the numbers each page printed. Nothing
was submitted and no account was used. Readable by a script today: StepStone.be, ictjob.be,
Talent.com and EURAXESS. JavaScript-only lists: VDAB, Actiris, Le Forem, imec. Blocked:
Jobat and Indeed (403), Jooble and LinkedIn (robots.txt), Optioncarrière (Cloudflare).
To repeat: rerun each URL pattern and compare counts, pausing about 1.5 s between reads
of the same host.

## Austria

Checked 2026-12-15 with one real search request per board, for the keyword "machine
learning" (derStandard: "data science"), read with a plain HTTP client that obeys
robots.txt. Same columns and recommendation key as the Spanish boards above. Most
Austrian boards are in German; ads for ML roles are often in English.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| AMS eJob-Room (jobs.ams.at) | search under `https://jobs.ams.at/public/emps/` | not read | `*` allows only `/public/emps/$` and disallows `/public/emps/`, so every search URL is refused | none | **web search** |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| StepStone.at | `https://www.stepstone.at/jobs/machine-learning` | yes, server-rendered list | disallows `/*?*`, so use path URLs only | "213 offene Stellenanzeigen" (also `"total":213` in the page data); loose: recruiters, a finance job, mechatronics; real hits from Rosendahl Nextrom, Viewpointsystem, St. Anna, Austro Control, WALTER GROUP | **connector**, with care: loose matching, path URLs only |
| karriere.at | `https://www.karriere.at/jobs/machine-learning` | yes, server-rendered | allows `*` | page title "aktuell 40+ offen"; hits from AGILOX, KNAPP, voestalpine, Infineon, BOKU. Python's urllib got HTTP 500; curl with a Firefox User-Agent got 200 | **connector**, with care |
| devjobs.at | `https://devjobs.at/jobs/machine-learning` (regions: `/jobs/machine-learning-wien-109166`, `-linz-86708`, `-steiermark-at`) | yes, server-rendered, salaries shown | disallows only `/jobs/search?` | "108 Stellenangebote gefunden"; IT-only board, good hits (KNAPP, OpenResearch, Viewpointsystem, Infineon). `?search=` redirects to the unfiltered list | **connector** |
| derStandard Jobs | `https://jobs.derstandard.at/p/s/data-science` (term pages; `/jobsuche/` gives 404) | yes, server-rendered | allows | "26 offene Stellen"; hits from Vienna Insurance Group and BOKU, many data-engineering ads | **connector**, with care: term pages only |
| willhaben Jobs | keyword search | not read | disallows `/*?*keyword=*` | none | **skip** |
| Indeed (at.indeed.com) | `https://at.indeed.com/jobs?q=machine+learning` | 403 | not checked | none | **web search** |
| Die Presse Karriere | `karriere.diepresse.com` | DNS failure | not checked | none | **skip** |
| LinkedIn | not read | not read | disallows agents (same robots.txt as in the Belgium check) | none | **web search** |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A791` (791 = Austria) | yes with a plain HTTP client | `/jobs` allowed (see the Belgium note) | loads; loose (PhDs, a freelance genetics ad); count not extracted | **connector** |
| AI Austria job board | `https://aiaustria.com/dbjobs-1` | yes | not checked | member-company ML ads, some months old (NXAI, Auphonic, Inmox, Straion, voestalpine, Anton Paar); the page shows personal contact addresses, not copied | monthly manual look |
| AIT jobs | `https://jobs.ait.ac.at/Jobs` | yes | not checked | job list with an "Unsolicited Application" category | monthly manual look |
| ISTA jobs | `https://ist.ac.at/en/jobs/` | yes | not checked | graduate school and postdoc calls | monthly manual look |
| TU Wien Computer Vision Lab | `https://cvl.tuwien.ac.at/category/jobs/jobs-active/` | yes | not checked | lab openings and student topics | monthly manual look |

### Hiring platforms seen at Austrian employers

The public feeds in section 2 work for Austrian employers too: Recruitee
(`https://<slug>.recruitee.com/api/offers/`: nyrahealth, emmiai; custom domains
`https://career.nx-ai.com/api/offers/` and career.accilium.com), Personio XML
(anyline-gmbh and lcm on .de, prewave on .com), Greenhouse (bitmovin,
indiesemiconductor; xund on the EU board) and Lever EU
(`https://api.eu.lever.co/v0/postings/blackshark?mode=json`). Austrian employers also use
softgarden (craftworks), JOIN (Viewpointsystem), kenjo (CASABLANCA), rexx (Silicon
Austria Labs), SuccessFactors (KNAPP), Workday (Cloudflight; NXP for TrustMotion),
BambooHR (Graphwise) and Breezy (OpenResearch), which were only read as pages or not at
all.

### How this section was built

Built 2026-12-15. One request per board, with a Firefox User-Agent, after checking
robots.txt for `Claude-User` and `*`; counts are the numbers each page printed. Nothing
was submitted and no account was used. Readable by a script today: StepStone.at,
karriere.at (with curl), devjobs.at, derStandard term pages and EURAXESS. Refused by
robots.txt: AMS, willhaben, LinkedIn. Blocked or down: Indeed (403), Die Presse (DNS).
To repeat: rerun each URL pattern and compare counts, pausing about 1.5 s between reads
of the same host.

## Netherlands

Checked 2026-12-15 with one real search request per board, for the keyword "machine
learning", read with a plain HTTP client that checks robots.txt. Same columns and
recommendation key as the Spanish boards above. Most Dutch boards are in Dutch; ML ads at
tech employers are often in English, and some of them ask for Dutch.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| werk.nl (UWV) | `https://www.werk.nl/werkzoekenden/vacatures/?zoekterm=machine%20learning` | not read: HTTP 302 redirect | no rule matches the path | none | **web search** |
| Werken voor Nederland (central government) | `https://www.werkenvoornederland.nl/vacatures?zoekterm=machine%20learning` | page loads (Dutch), but the results come by a script call, not in the HTML | no rule matches the path | no ML results read | **web search** |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| Magnet.me | `https://magnet.me/en/opportunities?query=machine%20learning` | yes, server-rendered list with employer, city, years asked and salary | `*` disallows `/en/*query=*`, so the keyword search is refused (read once by mistake, see below); ad pages `/en/opportunity/<id>/<slug>` and company pages `/en/company/<slug>` are allowed | 20 ML ads, English or Dutch: Demcon SeQso, Humanoid Application Center, Vantage AI, TomTom, Adyen, Prosus, Picnic, Sogeti, LINKIT, Sia Partners, Xccelerated, KLM (internship), TU Delft | **web search** for the keyword; single ad and company pages can be read |
| iamexpat.nl Jobs | `https://www.iamexpat.nl/career/jobs-netherlands?search=machine%20learning` | page loads (English), but the job list comes by script | no rule matches the path | page data says 199 items; no ML titles in the HTML | **web search** |
| Undutchables | `https://undutchables.nl/vacancies` | page loads; keyword search not tried | no rule matches the path | no ML ads on the first page | **skip** |
| Jobbird | `https://www.jobbird.com/nl/vacatures?s=machine+learning` | page loads (Dutch), but no results in the HTML | no rule matches the path | none | **skip** |
| Indeed (nl.indeed.com) | `https://nl.indeed.com/jobs?q=machine+learning` | 403 | `*` allows; `anthropic-ai` and other AI agents are disallowed on `/jobs` | none | **web search** |
| Nationale Vacaturebank | `https://www.nationalevacaturebank.nl/vacatures/machine-learning` | not read | robots.txt itself answers 403, which counts as refused | none | **skip** |
| Monsterboard.nl | `https://www.monsterboard.nl/vacatures/zoeken?q=machine-learning` | not read | robots.txt itself answers 403 | none | **skip** |
| Werkzoeken.nl | `https://www.werkzoeken.nl/vacatures/?what=machine+learning` | not read | robots.txt itself answers 403 | none | **skip** |
| YES!Delft talent board | `https://talents.yesdelft.com/` | page loads, but the list comes by script | allows | none read | **skip** |
| Techleap Finder (start-up directory) | `https://finder.techleap.nl/` | loads by script (134 words of HTML) | allows | none read | **skip** |
| LinkedIn | not read | not read | not checked today; not used | none | **web search** |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A798` (798 = Netherlands) | yes with a plain HTTP client (curl) | `/jobs` allowed: the longer `Allow: /jobs` beats `Disallow: /*?` | "Search results (304)"; loose, the keyword is ignored (first hit a molecular-biology post) | **connector**, with care |
| AcademicTransfer | `https://www.academictransfer.com/en/jobs/?q=machine+learning` | yes, server-rendered, English | `*` and `Claude-User` allowed; `ClaudeBot` disallowed | "Browse all 71 jobs" (71 academic, 6 non-academic); hits from TU Delft (postdoc in ML for catalysis data, PhD in multi-agent systems), UMCG (deep-learning postdoc), UvA | **connector** |
| ICAI labs list | `https://icai.ai/labs/` | yes | allows | list of university-industry AI labs, no jobs | monthly manual look |

### Hiring platforms seen at Dutch employers

The public feeds in section 2 work for Dutch employers too: Recruitee
(`https://<slug>.recruitee.com/api/offers/`: cyclomediatechnology, pacmed, noldus,
aiirinnovationsbv; custom domains careers.samotics.com and careers.xsens.com), Personio
XML (sourceag, ubiops), Workable (medis-medical-imaging) and Greenhouse (adyen, catawiki,
flowtraders, elastic, orbisk, imc; optiver gave 0 posts). Slugs that gave 404: picnic,
mollie, tiqets and bunq on Greenhouse; amberscript, datavibes and skinvision on Recruitee.
Dutch employers also use Ashby (Overstory, Innatera, Plumerai, Cradle) and Teamtailor
(Whiffle, blocked by robots.txt), which were only seen as links or not read. Some small
employers have no job page of their own and post only on Magnet.me (Vantage AI, Humanoid
Application Center).

### How this section was built

Built 2026-12-15. One request per board (two for EURAXESS: the plain search to find the
Netherlands code, then the filtered search), with a Firefox User-Agent, after checking
robots.txt for `Claude-User` and `*`; counts are the numbers each page printed. Nothing
was submitted and no account was used. The first robots check used Python's robotparser,
which ignores `*` wildcards, so the Magnet.me keyword search was read once although its
robots.txt disallows `/en/*query=*`; a wildcard-aware recheck of every URL read in this
pass found no other breach. Readable by a script today: AcademicTransfer, EURAXESS (curl)
and Magnet.me ad and company pages. Lists that load by script: Werken voor Nederland,
iamexpat.nl, Jobbird, YES!Delft, Techleap. Refused by robots.txt: Nationale
Vacaturebank, Monsterboard, Werkzoeken.nl and the Magnet.me keyword search. Blocked:
Indeed (403), werk.nl (302). To repeat: rerun each URL pattern and compare counts,
pausing about 1.5 s between reads of the same host.

## Denmark

Checked 2026-12-15 with one real search request per board where a search URL was known,
for the keyword "machine learning", read with a plain HTTP client that checks robots.txt.
Same columns and recommendation key as the Spanish boards above. Jobindex, Jobnet,
Jobdanmark and The Hub are covered by this project's Danish job-board connectors (the
Jobbank connector is blocked by Cloudflare), so they get a note here rather than a full
assessment; one plain request each still shows what a script can read. Most Danish boards
are in Danish; englishjobs.dk, jobsincopenhagen.com and Workindenmark are in English. ML ads
at tech employers are mostly in English, and some ask for Danish.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| Jobnet (state job centre board) | `https://job.jobnet.dk/CV/FindWork?SearchString=machine%20learning` | not read: HTTP 404 on this path ("Siden eksisterer ikke") | allows | none | **connector** |
| Workindenmark (state service for international job seekers) | portal `https://workindenmark.jobnet.dk/find-job` | front page `https://www.workindenmark.dk/` reads "1,750 Vacancies in our job portal"; the portal renders by script (75 words of HTML) | allows | none read | **skip** (the portal sits on a jobnet.dk host; check whether the Jobnet connector covers it) |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| Jobindex | `https://www.jobindex.dk/jobsoegning?q=machine+learning` | page loads (Danish, "33.000 job i dag"), but the results come by script | allows | none read; old ad links redirect to archive copies at `https://www.jobindexarkiv.dk/arkiv/vis/<id>` | **connector** |
| Jobdanmark | `https://www.jobdanmark.dk/?q=machine+learning` | front page loads (Danish, 514 words) and ignores the query; the search sits at `https://jobdanmark.dk/jobsoeger/find-job` (not read) | allows | none | **connector** |
| Jobbank | `https://jobbank.dk/job/?q=machine+learning` | not read | robots.txt itself answers 401/403, which counts as refused | none | **skip** (connector blocked by Cloudflare) |
| The Hub (Nordic start-up board) | `https://thehub.io/jobs?search=machine%20learning`; ads `https://thehub.io/jobs/<id>`; start-ups `https://thehub.io/startups/<slug>` | yes, server-rendered, English; ad and start-up pages read without login, closed ads included (marked "This job is no longer active") | allows | "Showing: 6 filtered jobs", all outside Denmark (Berlin, Gdańsk, Munich); its ad and start-up pages gave most of the Danish start-up rows (location, website, founding year, employee band, open jobs) | **connector** |
| StepStone DK | `https://www.stepstone.dk/jobsoegning` | page loads (452 words) with no results in the HTML; `/ledige-stillinger?q=machine%20learning` gives 404 | allows | none | **skip** |
| Indeed DK | `https://dk.indeed.com/jobs?q=machine+learning&l=K%C3%B8benhavn` | 403 ("Security Check") | allows | none | **web search** |
| englishjobs.dk | `https://englishjobs.dk/`; regions `/in/<region>`; remote `/jobs/remote` | front page loads (English): "6709 jobs available", by region; keyword URL not found | allows | none read | **web search** |
| jobsincopenhagen.com (Jobsin network) | `https://jobsincopenhagen.com/`; categories `/jobs/<Category>` | front page loads (English, 376 words); no keyword search seen | allows | none read | **skip** |
| Graduateland | `https://graduateland.com/jobs?keyword=machine+learning` | redirects to JobTeaser, `https://www.jobteaser.com/en/job-offers?keyword=machine+learning`; no results in the HTML | allows | none | **skip** |
| Seedtable (start-up list) | `https://seedtable.com/best-machine-learning-startups-in-copenhagen` | first 12 companies readable; the rest behind a free sign-up (not used) | allows | company list, no jobs | **skip** |
| Odense Robotics (cluster member lists) | `https://www.odenserobotics.dk/robotic-members/`, `/member-services/startups/` | pages load, but the member lists come by script | allows | none read | **skip** |
| LinkedIn | not read | not read | not checked today; not used | none | **web search** |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning%20Denmark` | yes, server-rendered (1,824 words) | allows | "Search results (6470)": loose, the first hits were not in Denmark; the Denmark country filter code was not looked up | **web search** |
| Academic Positions | `https://academicpositions.com/jobs/country/denmark` | yes | allows | "4 jobs in Denmark" (Aarhus University innovation posts); no row came from it | **skip** |
| Pioneer Centre for AI, jobs | `https://www.aicentre.dk/jobs` | yes, English | allows | PhD, postdoc, fellow and faculty posts across Danish universities, incl. a PhD in reinforcement learning for healthcare logistics and a DIAS Fellow in computer vision for robotics at SDU | monthly manual look |
| ITU vacancies | `https://en.itu.dk/About-ITU/Vacancies` | yes, English | allows | Postdoctoral Researcher in Explainable and Human-Centered Computer Vision, deadline 15 January 2027 | monthly manual look |
| University of Copenhagen, DIKU vacancies | `https://di.ku.dk/ominstituttet/ledige-stillinger/` | yes, Danish | allows | PhD fellowship in natural language processing | monthly manual look |
| Aarhus University, Computer Science vacancies | `https://cs.au.dk/about-us/vacancies/` | page loads, but the post list comes by script | allows | none read | **skip** |

### Hiring platforms seen at Danish employers

The public feeds in section 2 work for Danish employers too: Lever
(`https://api.lever.co/v0/postings/veo?mode=json`) and Recruitee on a custom domain
(`https://careers.trackman.com/api/offers/`). Danish employers also use Ashby (Teton),
Teamtailor (tembi, and Puzzel, which now owns Capturi), Workday (GN Group,
`gngroup.wd502.myworkdayjobs.com`), hr-manager (SKOV), Homerun (Trifork; its ML ad link
gave 404) and a Notion page (Ento); Halfspace sends applicants to Accenture's job search.
Many small start-ups have no job page of their own and post only on The Hub.

### How this section was built

Built 2026-12-15. One request per board, with a Firefox User-Agent and about 1.5 s
between reads of the same host, after a wildcard-aware robots.txt check (the `Claude-User`
group if present, else `*`; longest rule wins); counts are the numbers each page printed.
Nothing was submitted and no account was used. Readable by a script today: The Hub (search,
ad and start-up pages), EURAXESS, Academic Positions, the Pioneer Centre, ITU and DIKU
pages, and the Lever and Recruitee feeds. Lists that load by script: Jobindex, StepStone
DK, the Workindenmark portal, Odense Robotics, AU Computer Science. Refused by robots.txt:
Jobbank (401/403 on robots.txt itself). Blocked: Indeed DK (403). Moved: Jobnet's search
path (404) and Graduateland (now JobTeaser). To repeat: rerun each URL pattern and compare
counts.

## Ireland

Checked 2026-12-15 with one real search request per board where a search URL was known,
for the keyword "machine learning", read with a plain HTTP client that checks robots.txt.
Same columns and recommendation key as the boards above. No Irish job-board connector is
installed in this project; only the LinkedIn and freehire connectors cover Ireland. All
boards and ads read are in English; no ad read asked for Irish.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| JobsIreland (state job portal) | `https://jobsireland.ie/en-US/Search?Keywords=machine%20learning` | not read: the front page and this path return an empty page (the site renders by script) | allows | none | **skip** |
| publicjobs.ie (public-sector jobs) | vacancy board `https://publicjobs.tal.net/vx/lang-en-GB/mobile-0/appcentre-ext/brand-4/xf-423dd989250d/candidate/jobboard/vacancy/3/adv/` | yes, server-rendered list with filters (267 vacancies: 247 external recruiter, 13 publicjobs, 7 State Boards); keyword search not used | allows | no ML post in the list | monthly manual look |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| IrishJobs.ie (StepStone group) | `https://www.irishjobs.ie/jobs/<keyword>/in-<city>`, e.g. `/jobs/machine-learning/in-dublin` | yes, results in the HTML, with salary where given | allows | "55 Machine learning jobs in County Dublin + 30 km", most through one recruitment agency; employer ads include Daon (Data Scientist (Face Biometrics)) and a health insurer (Principal Applied AI & Data Scientist) | **connector** (a script can read it) |
| Jobs.ie (StepStone group) | `https://www.jobs.ie/jobs/<keyword>/in-<city>` | yes, results in the HTML | allows | "5 Machine learning jobs in County Dublin + 20 km" (agency data-scientist ads) | **skip** (same group as IrishJobs, fewer ads) |
| Indeed IE | `https://ie.indeed.com/jobs?q=machine+learning&l=Dublin` | 403 | allows | none | **web search** |
| Silicon Republic (tech news) | `https://www.siliconrepublic.com/jobs` | redirects to `/jobs-news/`, a news section; no job board found | allows | none | **skip** |
| Built In Dublin | search `https://builtindublin.ie/jobs?search=machine+learning`; ads `https://builtindublin.ie/job/<slug>/<id>`; companies `/company/<slug>` | company and ad pages read without login (removed ads say so, with the date); the search results load by script | allows | none from search; company and ad pages gave the Ubotica row and a closed Genesys ad | **web search** |
| LinkedIn | not read | not read | not checked today; not used | none | **connector** (existing) |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS, Ireland filter | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A763` | yes, server-rendered | allows | "Search results (65)": postdoc, research-assistant and research-fellow posts at UCC (incl. the INFANT centre), UCD, Maynooth and NIBRT; Ireland's country code is 763 | **connector** (a script can read it) |
| jobs.ac.uk, Ireland | `https://www.jobs.ac.uk/search/?keywords=machine+learning&location=Ireland` | yes | allows | 1 result in County Dublin (and 1 in Belfast, Northern Ireland) | **skip** |
| Universities' shared vacancy site | none found: Irish universities post on their own HR pages and on EURAXESS | | | | use EURAXESS |
| University and centre vacancy pages | UCD `https://www.ucd.ie/workatucd/jobs/` and `https://www.ucd.ie/cs/vacancies/`; UCC `https://www.ucc.ie/en/hr/vacancies/`; TCD `https://www.tcd.ie/scss/vacancies/`; Maynooth `https://www.maynoothuniversity.ie/human-resources/vacancies`; DCU `https://www.dcu.ie/people/jobs`; centres: `https://www.adaptcentre.ie/careers/`, `https://ceadar.ie/careers/`, `https://lero.ie/careers/`, `https://www.tyndall.ie/careers/`, `https://www.ichec.ie/careers` | yes, those read | allows | CeADAR Work Ready Graduate Data Scientist x 12; ADAPT Research Fellow in AI; Lero Research Assistant (Esports Data Analysis & Machine Learning); ICHEC quantum ML post | monthly manual look |

### Hiring platforms seen at Irish employers

Public feeds and lists that a script can read: Lever (`https://api.lever.co/v0/postings/cartrawler?mode=json`),
Greenhouse (`https://boards-api.greenhouse.io/v1/boards/intercom/jobs`, the board of Fin,
formerly Intercom), Ashby job pages (Protex AI, Inscribe, EdgeTier, Wayflyer, Nory,
Quantexa), BambooHR (`https://daoninc.bamboohr.com/careers/list`, deciphex), Personio
(output-sports) and Teamtailor (`https://huaweiireland.teamtailor.com/jobs`, with a
`/jobs.rss` feed). Lists that load by script: Workday (Valeo), IBM's careers search. CeADAR
hires through the UCD jobs site; several small firms use a talent-pool form or a CV upload
on their own careers page (EdgeTier, Pavement Management Services, NeuroBell).

### How this section was built

Built 2026-12-15. One request per board, with a Firefox User-Agent and about 1.5 s
between reads of the same host, after a wildcard-aware robots.txt check (the `Claude-User`
group if present, else `*`; longest rule wins); counts are the numbers each page printed.
Nothing was submitted and no account was used. Readable by a script today: IrishJobs,
Jobs.ie, the publicjobs vacancy board, EURAXESS with the Ireland filter, jobs.ac.uk, Built
In Dublin company and ad pages, and the Lever, Greenhouse, Ashby, BambooHR, Personio and
Teamtailor boards. Lists that load by script: JobsIreland, the Built In Dublin search.
Blocked: Indeed IE (403). Moved: Silicon Republic's jobs address (now news). To repeat:
rerun each URL pattern and compare counts.

## Finland

Checked 2026-12-15 with one real search request per board where a search URL was known,
for the keyword "machine learning", read with a plain HTTP client that checks robots.txt.
Same columns and recommendation key as the boards above. Connectors already installed in
this project that cover Finland: Kuntarekry, The Hub and LinkedIn. Most Finnish boards and
public-sector ads are in Finnish; Kuntarekry says its ads and forms are in Finnish or
Swedish only, with English recruitments listed apart.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| Työmarkkinatori (Job Market Finland, state portal) | `https://tyomarkkinatori.fi/en/personal-customers/vacancies?q=machine%20learning` | the page reads (English interface), but the vacancy list loads by script: no ad in the HTML | allows | none | **skip** |
| Valtiolle.fi (state jobs) | front page `https://valtiolle.fi/` (the `/en-US/` address redirects there) | yes, server-rendered front page in Finnish (newest jobs, jobs by location); keyword search not tried | allows | no ML post on the front page | monthly manual look |
| Kuntarekry (municipal jobs) | `https://kuntarekry.fi/en/` reads; `https://www.kuntarekry.fi/en/job-search/?keyword=machine%20learning` gave 404 | front page yes | allows | none; the connector found no ML ads before | **connector** (existing; low yield) |
| Work in Finland (state service for international talent) | `https://www.workinfinland.com/en/` | yes | allows | front page says "1164 English speaking jobs across Finland"; the jobs list was not opened | monthly manual look |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| Duunitori | `https://duunitori.fi/tyopaikat?haku=machine+learning&alue=Helsinki` | not read | robots.txt answered 401/403, so the site was left | none | **web search** |
| Oikotie Työpaikat | `https://tyopaikat.oikotie.fi/tyopaikat?hakusana=machine%20learning` | redirects to Oikotie Asunnot (housing); no job board at that address | allows | none | **skip** |
| Jobly | `https://www.jobly.fi/tyopaikat?search=machine%20learning` | 403 | allows | none | **web search** |
| Monster.fi | `https://www.monster.fi/tyopaikat?q=machine%20learning` | redirects to a bot-check page | allows | none | **skip** |
| Indeed FI | `https://fi.indeed.com/jobs?q=machine+learning&l=Helsinki` | 403 | allows | none | **web search** |
| The Hub (Nordic start-ups) | `https://thehub.io/jobs?countryCode=FI&search=machine%20learning` | yes, results in the HTML | allows | "Showing: 10 filtered jobs": Senior Machine Learning Engineer, Team Lead (Hoxhunt); Senior Machine Learning Engineer, AI Platform, Senior Data Scientist and Senior Engineering Manager, Ad Performance Recommendation (Smartly); calibration roles at IQM Quantum Computers; all Helsinki or Espoo | **connector** (existing; a script can read it) |
| LinkedIn | not read | not read | not checked today; not used | none | **connector** (existing) |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS, Finland filter | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A760` | yes, server-rendered | allows | "Search results (88)": the first page holds University of Helsinki posts and Aalto postdoctoral, doctoral and professor posts; Finland's country code is 760 (from the page's country list) | **connector** (a script can read it) |
| Universities' shared vacancy site | none found: each university posts on its own page and on EURAXESS | | | | use EURAXESS |
| University vacancy pages | Aalto `https://www.aalto.fi/en/open-positions` (Workday behind it); University of Helsinki `https://jobs.helsinki.fi/`; LUT `https://www.lut.fi/en/about-us/come-work-us/open-positions`; UEF `https://www.uef.fi/en/career-opportunities-for-all-staff`; JYU `https://www.jyu.fi/en/about-us/work-with-us`; FCAI `https://fcai.fi/open-positions`; VTT `https://www.vttresearch.com/en/careers/come-and-build-future-vtt` | Aalto, Helsinki, FCAI and VTT read; LUT, UEF and JYU links seen, not read; the Tampere and Oulu paths tried gave 404, and oulu.fi answered 403 on a research page, so that site was left | allows (those read) | Aalto: Doctoral Researcher in Physics-Enhanced Machine Learning for Floating Offshore Wind Digital Twins and an open application; VTT: Thesis Worker, Hyperspectral Imaging and Machine Learning for Textile Recycling; FCAI: no open positions | monthly manual look |

### Hiring platforms seen at Finnish employers

Public feeds and lists that a script can read: Teamtailor is the most common (`/jobs.rss`
feeds at Aiforia, Kuva Space, Lingsoft, Siili, Wapice, CubiCasa, Vincit and Futurice; job
lists at IPRally and Seaber), Greenhouse (`https://boards-api.greenhouse.io/v1/boards/oura/jobs`,
101 jobs), Ashby (`https://api.ashbyhq.com/posting-api/job-board/hoxhunt`, 17 jobs; Reaktor's
ads), Talentadore (VTT) and Gofore's careers RSS. capaloai.teamtailor.com refuses its RSS in
robots.txt. Lists that load by script or sit behind an account: Workday (Aalto), SuccessFactors
(Wärtsilä, open application needs a candidate profile), Nokia's Oracle job search. Several
small firms take open applications by a careers mailbox or form on their own page (MVision AI,
Utopia Analytics, Procemex, CubiCasa).

### How this section was built

Built 2026-12-15. One request per board, with a Firefox User-Agent and about 1.5 s
between reads of the same host, after a wildcard-aware robots.txt check (the `Claude-User`
group if present, else `*`; longest rule wins); counts are the numbers each page printed.
Nothing was submitted and no account was used. Readable by a script today: The Hub,
EURAXESS with the Finland filter, the Valtiolle.fi and Kuntarekry front pages, Work in
Finland's front page, the Aalto and University of Helsinki vacancy pages, and the Teamtailor,
Greenhouse and Ashby boards. Lists that load by script: Työmarkkinatori. Blocked: Duunitori
(robots.txt 401/403), Jobly and Indeed FI (403), Monster.fi (bot check). Moved: Oikotie's job
address (now housing). To repeat: rerun each URL pattern and compare counts.

## Sweden

Checked 2026-12-15 with one real search request per board where a search URL was known,
for the keyword "machine learning", read with a plain HTTP client that checks robots.txt.
Same columns and recommendation key as the boards above. Connectors already installed in
this project that cover Sweden: The Hub and LinkedIn. The state employment service publishes
every Platsbanken ad through an open JobSearch API that needs no key; it was the richest
source today. Public-sector and many company ads are in Swedish; tech start-ups mostly
write in English.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| Platsbanken (Arbetsförmedlingen, state portal) | `https://arbetsformedlingen.se/platsbanken/annonser?q=machine%20learning` | the page reads, but the ad list loads by script: no ad in the HTML | allows | none in the HTML | **skip** (use the API below) |
| JobSearch API (Arbetsförmedlingen / JobTech, all Platsbanken ads) | `https://jobsearch.api.jobtechdev.se/search?q=machine%20learning&limit=100` (also `&municipality=` or `&region=` codes for a city) | yes, JSON, no key | allows | "machine learning" 163 ads; maskininlärning 165, data scientist 29, NLP 10, datorseende 9, computer vision 7 (deep learning and reinforcement learning match loosely: 862 and 632); 276 distinct ads over all terms, each with employer, city, deadline, application link and required languages. Led to Volumental, Univrses, ManoMotion, Modulai, Q Innovations, AFRY, Arm, Nordea, Saab, FOI, RISE and most PhD and postdoc calls | **connector** (a script can read it) |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| Indeed SE | `https://se.indeed.com/jobs?q=machine+learning&l=Stockholm` | 403 | allows | none | **web search** |
| Monster.se | `https://www.monster.se/` | not read | robots.txt answered 401/403, so the site was left | none | **skip** |
| Jobbsafari | `https://jobbsafari.se/` | not read | robots.txt answered 401/403, so the site was left | none | **skip** |
| Blocket Jobb | `https://jobb.blocket.se/` | the name did not resolve | not checked | none | **skip** |
| The Hub (Nordic start-ups) | `https://thehub.io/jobs?countryCode=SE&search=machine%20learning` | yes, results in the HTML | allows | "Showing: 6 filtered jobs": Software Engineer - Machine Learning or Computer Vision and two other roles (Volumental), Machine Learning Engineer (COODY), Senior Backend Engineer (Voi), Product Manager (Qurrent); all Stockholm | **connector** (existing; a script can read it) |
| LinkedIn | not read | not read | not checked today; not used | none | **connector** (existing) |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS, Sweden filter | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A770` | yes, server-rendered | allows | "Search results (307)" (6470 without the country filter); Sweden's country code is 770; not opened one by one | **connector** (a script can read it) |
| Varbi (vacancy system of several universities, among them SU, KTH and UU) | `https://su.varbi.com/what:findjob/?showresult=1&nologin=1`; ads at `https://<uni>.varbi.com/se/what:job/jobID:<id>/` | the page reads, but its text held only the search form, no job rows | allows | none in the HTML; Varbi ads do reach the JobSearch API (Uppsala University ads link to `uu.varbi.com`) | **connector** via the JobSearch API |
| ReachMee (LiU and several other universities) | LiU feed `https://liu.se/rss/liu-jobs-en.rss` (redirects to a ReachMee feed) | yes, RSS | allows | 26 mentions of "machine learning" in LiU's feed: a postdoc in machine learning for materials design, a structural-biology post that trains models, others asking for generative-AI or ML skills | **connector** (RSS a script can read) |
| University vacancy pages | SU `https://www.su.se/english/about/working-at-su/jobs` (applications go through Varbi); UmU `https://umu.se/en/work-with-us/open-positions` (list in the HTML); Chalmers `https://www.chalmers.se/en/about-chalmers/work-with-us/vacancies/`; LiU `https://liu.se/en/work-at-liu/vacancies`; UU `https://www.uu.se/en/about-uu/join-us/jobs-and-vacancies` | all read; KTH's `https://www.kth.se/en/om/work-at-kth/lediga-jobb` gave 404 | allows (those read) | UmU: postdoc in causally trustworthy AI for fraud detection; Chalmers and UU: no job list in the page text | monthly manual look |
| WASP positions (national AI programme) | `https://wasp-sweden.org/positions/` | yes | allows | about 430 position links, PhD and postdoc posts across Swedish universities (for example probabilistic machine learning, multimodal learning); not opened one by one | monthly manual look |
| AI Sweden careers | `https://careers.ai.se/jobs` (Teamtailor) | yes | allows | "2 jobs": AI & Cybersecurity Talent Exchange 2027 and Master thesis program 2027 | monthly manual look |
| Lund University research portal | `https://portal.research.lu.se/en/organisations/computer-vision-and-machine-learning/` | not read | robots.txt answered 403, so the site was left | none | **skip** |

### Hiring platforms seen at Swedish employers

Teamtailor is by far the most common, with public job lists a script can read: Zenseact,
Univrses, Volumental, Modulai, ManoMotion, Kognic, Qamcom, RaySearch, Westermo, Predge, Intui,
Deep Forestry, Embark Studios, Combine, Softhouse, Chalmers Industriteknik, Tobii, Mentice,
Spiideo, RISE (`https://career.ri.se`) and AI Sweden, plus Embedl, Aira and Anyfin on their own
domains (Teamtailor-style `/jobs/<id>-<title>` addresses). Others seen: Ashby (Q Innovations),
Jobylon (Furhat; Einride's list loads by script), HaileyHR (ContextVision), BambooHR (Visage
Technologies), SmartRecruiters (AFRY, H&M), aplitrak (Saab,
Axis), easycruit (FOI), Workday (Hitachi Energy, and Workday's own Stockholm roles), ReachMee
(LiU and other universities) and Deel (Klarna; the board returned no text). career.hm.com
refuses automated reads in robots.txt. Several firms invite open applications on their own
page (ContextVision, Viscando, Algoryx, Visage, Truecaller, Embedl, Combine; Qamcom has an
"Open job application" ad).

### How this section was built

Built 2026-12-15. One request per board, with a Firefox User-Agent and about 1.5 s
between reads of the same host, after a wildcard-aware robots.txt check (the `Claude-User`
group if present, else `*`; longest rule wins); counts are the numbers each page printed.
Nothing was submitted and no account was used. Readable by a script today: the JobSearch
API, The Hub, EURAXESS with the Sweden filter, LiU's ReachMee RSS feed, the WASP positions
page, the Umeå University list and the Teamtailor career sites. Lists that load by script:
Platsbanken's web page, the Varbi search page, Einride's Jobylon page and Klarna's Deel board.
Blocked: Indeed SE (403), Monster.se and Jobbsafari (robots.txt 401/403), career.hm.com and
portal.research.lu.se (robots.txt 403). Gone: jobb.blocket.se (name does not resolve). To
repeat: rerun each URL pattern and compare counts.

## Norway

Checked 2026-12-15 with one real search request per board where a search URL was known,
for the keyword "machine learning" (plus a few Norwegian and English terms on the two boards
that answered best), read with a plain HTTP client that checks robots.txt. Same columns and
recommendation key as the boards above. Connectors already installed in this project that
cover Norway: The Hub and LinkedIn. FINN and NAV's arbeidsplassen.no both serve their search
results in the HTML and show a working-language filter (Norsk / Engelsk), so a script can
read them and tell English-friendly ads apart. Public-sector, bank and consultancy ads are
mostly in Norwegian; start-ups and research institutes often write in English.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| NAV arbeidsplassen.no (state portal) | `https://arbeidsplassen.nav.no/stillinger?q=machine%20learning` | yes, results in the HTML, with filters for working language (Arbeidsspråk) and place | allows | "machine learning" 19 ads (120 positions); maskinlæring 37 ads, computer vision 21, data scientist 19, deep learning 19; working-language filter on "machine learning": Engelsk 16, Norsk 12. Led to the NORCE, NTNU, UiT, UiB, UiS, Military Academy and Norsk Regnesentral posts | **connector** (a script can read it) |
| NAV public ad feed (pam-public-feed) | documented by NAV for re-use of all ads | needs a token fetched from NAV's token endpoint | not checked | not requested: a token request is outside this run's limits (see Question in the run report) | **skip** for now; use the HTML search above, or ask before fetching a token |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| FINN jobb (the main private board) | `https://www.finn.no/job/search?q=machine%20learning`; ads at `https://www.finn.no/job/ad/<id>` | yes, results and ads in the HTML; each ad shows employer, deadline, working language (Arbeidsspråk) and home-office level | allows | "23 ledige stillinger i 22 annonser" (Norsk 13, Engelsk 14); maskinlæring 120 ads (305 positions, loose match), data scientist 61, deep learning 25, computer vision 9. Led to Adigo, NEC OncoImmunity, Vend, Modulai, Sopra Steria, Fremtind, Statkraft, Statsbygg, Brønnøysundregistrene, Sparebanken Norge, Differ, AIMZ, Vard and KSAT | **connector** (a script can read it) |
| The Hub (Nordic start-ups) | `https://thehub.io/jobs?countryCode=NO&search=machine%20learning` | yes, results in the HTML | allows | 4 jobs: Senior Full Stack Engineer GIS / AI, Data Engineer and an internship (SurplusMap), Senior Embedded Software Engineer (Monil); none model-building; all Oslo | **connector** (existing; a script can read it) |
| Indeed NO | not tried | not tried | not checked | none | **web search** (Indeed blocked automated reads in the other Nordic runs) |
| LinkedIn | not read | not read | not checked today; not used | none | **connector** (existing) |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS, Norway filter | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A768` | yes, server-rendered | allows | "Search results (138)" (6469 without the country filter); Norway's country code is 768; not opened one by one | **connector** (a script can read it) |
| Jobbnorge (vacancy system of the universities and many public bodies) | `https://www.jobbnorge.no/`; ads at `https://www.jobbnorge.no/en/available-jobs/job/<id>/<slug>` | the search needs JavaScript (the page text says "Søket ditt gav ingen treff"); `/en/available-jobs?searchText=` gave 404 | allows | none from its own search; its ads are listed in the HTML of the university pages below and reach NAV and FINN | **skip** the search; read the university lists |
| University vacancy pages | NTNU `https://www.ntnu.edu/vacancies` (71 Jobbnorge ads in the HTML); UiO `https://www.uio.no/english/about/vacancies/academic/` (24 Jobbnorge ads); NTNU AI Lab `https://www.ntnu.edu/ailab/vacancies`; UiT Machine Learning Group `https://machine-learning.uit.no/positions`; UiB `https://www.uib.no/en/vacancies` gave 404 | yes (those read) | allows | NTNU AI Lab: Postdoctoral Fellow in Detecting AI-Generated Documents; NTNU and UiT ML posts also reached NAV; UiO's list held no ML post on the day | **connector** for the NTNU and UiO lists; monthly manual look for the group pages |
| Research institutes | SINTEF `https://www.sintef.no/en/sintef-group/career/vacant-positions/` (2 English posts, none ML; more in its Norwegian list); NORCE `https://karriere.norceresearch.no/en` (Teamtailor); Simula `https://boards-api.greenhouse.io/v1/boards/simula/jobs` (3 jobs, one an Open Application); Norsk Regnesentral `https://nr.no/en/about/careers/`; FFI `https://www.ffi.no/jobb-og-karriere/ledige-stillinger` (Norwegian, Webcruiter) | yes | allows | NORCE: Research Scientist - Embedded AI and Intelligent Sensor Systems (Bergen); FFI: Forsker - bilde- og signalbehandling (Kjeller); NR: summer research-assistant jobs | monthly manual look (Simula and NORCE feeds a script can read) |

### Hiring platforms seen at Norwegian employers

Teamtailor is the most common, with public job lists a script can read: Zeabuz, OptoScale,
Spoor (`https://careers.spoor.ai`), Braive (`https://careers.braive.com`), HySpex
(`https://careers.hyspex.com`), DIPS (`https://karriere.dips.com`), NORCE and Aize; Argeo links
one but its `/jobs` page gave 404. Others seen: Greenhouse (Simula; Cognite's EU board, read
through `https://boards-api.greenhouse.io/v1/boards/cognite/jobs`, 55 jobs, because the
`boards-api.eu.greenhouse.io` host did not resolve), BambooHR (Zivid, Intelecy; lists load by
script), Recruitee (Blueye, `/api/offers/`), talentech (ScaleAQ), mojob (Navtor; loads by
script), vouch.careers (MOBAI), Webcruiter (FFI) and Jobbnorge (universities). Several firms
invite open applications on their own page (Solwr, Intelecy, Sekal, Solution Seeker, NablaFlow,
7Analytics, IDEAS, InPhase, MOBAI, Pions; Simula has an "Open Application" ad). Teamtailor job
feeds (`/jobs.rss`) and Ashby boards were not tried.

### How this section was built

Built 2026-12-15. One request per board, with a Firefox User-Agent and about 1.5 s
between reads of the same host, after a wildcard-aware robots.txt check (the `Claude-User`
group if present, else `*`; longest rule wins); counts are the numbers each page printed.
Nothing was submitted and no account was used. Readable by a script today: NAV
arbeidsplassen.no, FINN (search and ad pages), The Hub, EURAXESS with the Norway filter, the
NTNU and UiO vacancy lists, the Greenhouse boards and the Teamtailor career sites. Lists that
load by script: the Jobbnorge search, BambooHR boards and mojob. Blocked: oncoimmunity.com
(HTTP 403); stcorp.no and disruptive-technologies.com/careers (robots.txt). Not tried: Indeed
NO, Teamtailor RSS feeds and NAV's token-based feed. To repeat: rerun each URL pattern and
compare counts.

## United Kingdom

Checked 2026-12-15 with one real search request per board where a search URL was known,
for the keyword "machine learning", read with a plain HTTP client that checks robots.txt.
Same columns and recommendation key as the boards above. Many large UK boards refuse
automated reads (Indeed, Totaljobs, Adzuna, Civil Service Jobs); the ones that answered serve
their results in the HTML. Work in the UK needs a visa for the job seeker, so this section
also records the Home Office sponsor register and the Skilled Worker salary rules; every row
of `companies-uk.md` carries its register result.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| Find a Job (DWP, state portal) | `https://findajob.dwp.gov.uk/search?q=machine+learning` | not shown: the first request got no answer, the second an error page ("Something went wrong") | allows | none | **web search**; retry another day |
| Civil Service Jobs (government posts, including Dstl) | `https://www.civilservicejobs.service.gov.uk/csr/index.cgi` | no: bot-check page ("Quick Check Needed") | not checked | none | **skip** for scripts; manual look for Dstl, Met Office and other public posts |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| Reed | `https://www.reed.co.uk/jobs/machine-learning-jobs` (25 per page) | yes, results in the HTML; filters include "Visa sponsorship" | allows | "1,059 Machine Learning Jobs" (loose match; many data and software roles); the Visa sponsorship filter showed 1 | **connector** (a script can read it) |
| CV-Library | `https://www.cv-library.co.uk/machine-learning-jobs`; ads at `https://www.cv-library.co.uk/job/<id>/<slug>` | yes, results in the HTML | allows | "Displaying 1 - 20 of 245 jobs"; led to Capital One UK's Distinguished Engineer - Machine Learning (London) | **connector** (a script can read it) |
| Indeed UK | `https://uk.indeed.com/jobs?q=machine+learning` | no: HTTP 403 bot check | not reached | none | **web search** |
| Totaljobs | `https://www.totaljobs.com/jobs/machine-learning` | no: bot-check page ("Challenge Validation") | not reached | none | **web search** |
| Adzuna UK | `https://www.adzuna.co.uk/jobs/search?q=machine%20learning` | not read | disallows the search path | none | **skip** for scripts |
| Guardian Jobs | `https://jobs.theguardian.com/searchjobs/?Keywords=machine+learning` | no: redirects to a Guardian notice page about the jobs site | not checked | none | **skip** |
| Work in Startups | `https://workinstartups.com/job-board/jobs/?q=machine+learning` | not read | disallows the search path | none | **skip** for scripts |
| aijobs.net | `https://aijobs.net/` | not read | disallows `/` | none | **skip** for scripts |
| Welcome to the Jungle | `https://www.welcometothejungle.com/en/jobs?query=machine%20learning` | not read | disallows the search path | none | **skip** for scripts |
| Y Combinator Work at a Startup | `https://www.workatastartup.com/jobs` | the list loads by script (empty HTML) | allows | none | **skip** for scripts |
| 80,000 Hours job board | `https://jobs.80000hours.org/` | the list loads by script | allows | none | **skip** for scripts |
| LinkedIn | not read | not read | not checked today; not used | none | **connector** (existing) |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| jobs.ac.uk (universities and institutes) | `https://www.jobs.ac.uk/search/?keywords=machine+learning`; ads at `https://www.jobs.ac.uk/job/<code>/<slug>` | yes, results in the HTML with employer, department, salary, date placed and closing date | allows | "253 Jobs Found"; led to the Oxford, Cambridge, Imperial, UCL, Manchester and King's College posts in section 2 of `companies-uk.md` (postdocs, fellows, a lecturer post and a fixed-term senior ML engineer) | **connector** (a script can read it) |
| EURAXESS | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A771` | yes, server-rendered | allows | 6,607 results without a country filter; the United Kingdom's country code is 771; the filtered search was not run | **connector** (a script can read it) |
| Research institutes | Alan Turing Institute `https://www.turing.ac.uk/opportunities-turing`; Francis Crick Institute `https://www.crick.ac.uk/careers-and-study/vacancies` | yes | allows | Crick: AI/ML Postdoctoral Fellow (reference R1306); Turing: its vacancies sit on a separate Eploy site (`https://alanturinginstituteweb.eploy.net/`), not read | monthly manual look |

### Hiring platforms seen at UK employers

Ashby is the most common at start-ups, then Greenhouse, both with public job lists a script can
read (Ashby: `https://jobs.ashbyhq.com/<company>`, data in the page's `__appData`; Greenhouse:
`https://boards-api.greenhouse.io/v1/boards/<company>/jobs`). Also seen: Workable (widget API
`https://apply.workable.com/api/v1/widget/accounts/<company>`), Recruitee (`/api/offers/`),
Lever, Teamtailor, HiBob, BambooHR, Rippling, Pinpoint, join.com, Workday, Oracle and iCIMS, plus
own job searches at Amazon (`https://www.amazon.jobs/en/search.json?base_query=machine%20learning&normalized_country_code%5B%5D=GBR`,
49 UK hits) and Apple (`https://jobs.apple.com/en-gb/search?search=machine%20learning&location=united-kingdom-GBR`,
51 results). Blocked company sites: roke.co.uk and bloomberg.com (HTTP 403), baesystems.com and
thalesgroup.com (bot check), helsing.ai and fujitsu.com (HTTP 429 on robots.txt), xmos.com (HTTP
406), robots.ox.ac.uk (VGG pages), bristolroboticslab.com and qube-rt.com/careers (robots.txt).

### Sponsor register and Skilled Worker salary rules

- **Register of licensed sponsors (workers):** https://www.gov.uk/government/publications/register-of-licensed-sponsors-workers
  ("Last updated: 14 December 2026"). The CSV read was
  https://assets.publishing.service.gov.uk/media/6b1fb326aa474bcabefc4711/SP_-_Worker_and_Temporary_Worker_Web_Register_-_2026-12-14.csv
  (file date 2026-12-14; columns: organisation name, town, county, type and rating, route). The
  file changes several times a week, so recheck a name before applying. Names were matched after
  dropping legal forms; a firm whose own pages name a different legal entity (for example a
  footer name) was also looked up under that name.
- **Minimum salary** (https://www.gov.uk/skilled-worker-visa/your-job): "The minimum salary for
  the type of work you'll be doing is whichever is the highest of: £41,700 per year; the 'going
  rate' for the type of work you'll be doing." And: "If you do not meet the usual salary
  requirements, and you do not work in healthcare or education, you might still be eligible if
  your salary will be at least £33,400 per year." An employer without a licence "will need to
  pay a fee - £611 for small businesses and charities or £1,682 for medium and large
  organisations. It usually takes around 8 weeks to process a licence application."
- **When you can be paid less** (https://www.gov.uk/skilled-worker-visa/when-you-can-be-paid-less):
  "You can be paid 70% of your job's standard going rate if your salary will be at least £33,400
  per year and one of the following applies: you're under 26 on the date you apply; you're
  currently in the UK on a Student visa ...; you're currently in the UK on a Graduate visa ...";
  "Your total stay in the UK cannot be more than 4 years if you apply for one of these reasons."
  PhD: "If you have a science, technology, engineering or maths (STEM) qualification, you can be
  paid 80% of your job's standard going rate, as long as you will still be paid at least £33,400
  a year. If you have a non-STEM qualification, you can be paid 90% ... at least £37,500 a year."
  Postdocs: "You can be paid 70% of your job's standard going rate if you'll be working in a
  postdoctoral position in certain science or higher education roles" (codes 2111-2119, 2162,
  2311). Immigration salary list: "You must be paid at least £33,400 per year".
- **Going rates** (https://www.gov.uk/government/publications/skilled-worker-visa-going-rates-for-eligible-occupations/skilled-worker-visa-going-rates-for-eligible-occupation-codes),
  standard going rate per year: 2134 programmers and software development professionals £54,700;
  2433 actuaries, economists and statisticians (includes statistical data scientists) £55,100;
  2162 other researchers, unspecified discipline £43,600. Worked out from the rules above (not a
  gov.uk figure): 70% of £54,700 is £38,290, so a new entrant in code 2134 needs at least £38,290.

### How this section was built

Built 2026-12-15. One request per board, with a Firefox User-Agent and about 1.5 s between
reads of the same host, after a wildcard-aware robots.txt check (the `Claude-User` group if
present, else `*`; longest rule wins); counts are the numbers each page printed. Nothing was
submitted and no account was used. Readable by a script today: Reed, CV-Library, jobs.ac.uk,
EURAXESS, the gov.uk register page and CSV, and the Ashby, Greenhouse, Workable and Recruitee
boards. Lists that load by script: Work at a Startup and 80,000 Hours. Blocked: Indeed (HTTP
403), Totaljobs and Civil Service Jobs (bot check), Adzuna, Work in Startups, aijobs.net and
Welcome to the Jungle (robots.txt); Find a Job gave an error page. Not tried: the EURAXESS UK
filter, jobs.ac.uk searches for other terms, Reed and CV-Library ads one by one. To repeat:
rerun each URL pattern and compare counts, and download the newest register CSV from the
register page.

## Germany

Checked 2026-12-15 with one real search request per board where a search URL was known,
for the keyword "machine learning" (plus a few English and German terms on the two boards
that answered best), read with a plain HTTP client that checks robots.txt. Same columns and
recommendation key as the boards above. Connectors already installed in this project that
cover Germany: arbeitsagentur (the federal employment agency's Jobbörse), arbeitnow and
LinkedIn; they were not re-tested in this run. StepStone serves its results as JSON inside
the HTML, and englishjobs.de lists only ads it marks as English-speaking, so a script can read
both. Most StepStone ads carry German titles with the "(m/w/d)" gender tag; start-ups,
research institutes and foreign groups more often write in English.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| Bundesagentur für Arbeit, Jobbörse (state portal) | read through the installed arbeitsagentur connector | yes (connector) | not re-checked | not re-tested in this run | **connector** (existing) |
| Make it in Germany (federal portal for foreign workers), job listings | `https://www.make-it-in-germany.com/en/working-in-germany/job-listings` | answered with a Radware bot-check page | not reached | none | **skip** (bot check) |
| service.bund.de (federal public-sector vacancies) | `https://www.service.bund.de/Content/DE/Stellen/Suche/Formular.html?nn=4642046&view=processForm&searchText=machine+learning` | not read | disallows the job-search path | none | **skip**; **web search** for public-sector posts |
| interamt.de (public-sector vacancies) | `https://www.interamt.de/koop/app/trefferliste?suchbegriff=machine+learning` | HTTP 302 into a session page | not checked | none | **skip** |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| StepStone.de (the main private board) | `https://www.stepstone.de/jobs/machine-learning` (term in the path, words joined by hyphens); ads at `https://www.stepstone.de/stellenangebote--<slug>--<id>-inline.html` | yes, 25 results per page as JSON in the HTML (`__PRELOADED_STATE__`, with title, employer, city, date and ad link); filters for date posted and home office | allows | "machine learning" 1,276 ads (date filter: 45 in the last 24 hours, 239 in 7 days, 1,210 in 30 days); also read: computer-vision, deep-learning, reinforcement-learning, bildverarbeitung, machine-learning-engineer. Led to WeSort.AI, Quantum Systems, Schwarz Digits, SIMI, Sightwise, secunet, Rheinmetall Electronics, Smiths Detection, Medical AI Analytics and Information, Aleph Alpha, dida, inovex, Bosch, Autodesk, eBay, NC GROUP, HMS Analytical Software, crossnative, Cofinpro, KLA and Universität der Bundeswehr München | **connector** (a script can read it) |
| englishjobs.de (aggregator of English-speaking jobs) | `https://englishjobs.de/jobs/machine_learning` (term in the path, words joined by underscores) | yes, results in the HTML (title, employer, city, date); most result links are script links, so the ad itself must be found at the employer | allows | "2314 machine learning English-speaking jobs in Germany"; "Include languages" filter; also read: computer_vision, deep_learning, reinforcement_learning. Led to Batch Robotics, ODD Europe, SpiNNcloud (now Sparxity), EASE, HeiGIT, Promethion Industries, Cohere, Airbus (Hamburg), Wayve, Audible, anvajo, LiveEO and a ZEISS internship | **connector** (a script can read it) |
| arbeitnow (English-friendly German board) | read through the installed arbeitnow connector | yes (connector; no server-side keyword search) | not re-checked | not re-tested in this run | **connector** (existing) |
| Berlin Startup Jobs | `https://berlinstartupjobs.com/engineering/` (category page); keyword search `?s=` loads by script | category page yes, in the HTML (126 engineering jobs) | allows | Led to LANIAKEA Solutions (Applied ML Engineer), DATATRONiQ (Senior Data Scientist, ML and signal processing) and Promethion Industries | monthly manual look (the category page a script can read) |
| Munich Startup job board | `https://www.munich-startup.de/jobs/` | yes, in the HTML | allows | 37 listings, none read one by one | monthly manual look |
| Indeed DE | keyword search on de.indeed.com | HTTP 403 | not reached | none | **skip** |
| Monster.de, Jobware, jobvector, Welcome to the Jungle, aijobs.net | keyword search pages | not read | disallow the search paths | none | **skip** |
| datacareer.de (data-science board) | keyword search page | HTTP 403 | not reached | none | **skip** |
| germantechjobs.de | `https://germantechjobs.de/jobs/Machine-Learning/all` | a script loader page ("Almost ready") | not checked | none | **skip**; **web search** |
| startup.jobs, Germany ML list | `https://startup.jobs/machine-learning-jobs/germany` | 404 (one try) | not checked | none | **skip** |
| LinkedIn, XING, Glassdoor | not read | not read | not checked; not used | none | **connector** for LinkedIn (existing); XING and Glassdoor not tried |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS, Germany filter | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A794` | yes, server-rendered | allows | 247 results (6,607 without the country filter); Germany's country code is 794; not opened one by one | **connector** (a script can read it) |
| academics.de (academic and research jobs; Zeit group) | `https://www.academics.de/stellenanzeigen?q=machine+learning` (`/jobs?q=` redirects here) | yes, in the HTML, with an employer-type filter (research institutes, universities, companies) | allows | 28 results | **connector** (a script can read it) |
| Zeit jobs (same platform as academics.de) | `https://jobs.zeit.de/stellenanzeigen?q=machine+learning` | yes, in the HTML | allows | 25 results, mostly the same ads as academics.de | **skip** (duplicate of academics.de) |
| Fraunhofer job portal (all institutes) | `https://jobs.fraunhofer.de/search/?q=machine+learning&locale=en_US` | yes, in the HTML (SuccessFactors) | allows | 136 results, mostly theses, student and research-assistant posts | **connector** (a script can read it) |
| Max Planck Society job board | `https://www.mpg.de/stellenboerse?sortBy=date&keywords=machine+learning` | yes, but the keyword parameter seemed to be ignored (filters by category and region) | allows | none read | monthly manual look |
| DLR job portal | `https://www.dlr.de/de/karriere-und-nachwuchs/stellenangebote` | portal page yes; the keyword site search returned "Keine Ergebnisse" | allows | none from the search | monthly manual look |
| DFKI job list | `https://jobs.dfki.de/ausschreibungen.html` | the job table loads by script | allows | none read | **skip** the list; monthly manual look |
| Helmholtz Association job list | `https://www.helmholtz.de/karriere/stellenangebote/` | 404 (one try) | not checked | none | **skip** |
| Max Planck Institute for Intelligent Systems | `https://is.mpg.de/` | answered with a bot-detection page | not reached | none | **skip** |

### Hiring platforms seen at German employers

Personio is the most common, with public XML feeds a script can read at
`https://<company>.jobs.personio.de/xml` or `.com/xml`: LiveEO, dida, anvajo, Apheris, Comma
Soft, TNG, Floy, ImFusion, Blickfeld, Franka Robotics (the feeds of CELUS and Vara were empty;
the Zuse Institute's gave 404). Others seen: Greenhouse (KONUX; constellr's EU board, read
through `https://boards-api.greenhouse.io/v1/boards/constellrgmbh/jobs`), Ashby (Sereact,
Focused Energy, DeepL; the `jobs.ashbyhq.com/<company>` page), Teamtailor (Aignostics, its RSS
feed empty; Korial, its RSS path gave 404), Recruitee (scieneers; the API path gave 404), the
Fraunhofer SuccessFactors portal, and own job portals (MVTec, NEURA Robotics, appliedAI,
inovex). Several employers publish an "Initiativbewerbung" or "Unsolicited Application" route:
on Personio (ImFusion, anvajo, Blickfeld), on their careers pages (XITASO, Merantix Momentum,
MotionMiners, Averbis, jung diagnostics, inovex, Comma Soft, Alexander Thamm, sentin, Mindpeak,
NEURA Robotics), or as a talent pool (KONUX, Aignostics, Motius).

### How this section was built

Built 2026-12-15. One request per board, with a Firefox User-Agent and about 1.5 s
between reads of the same host, after a wildcard-aware robots.txt check (the `Claude-User`
group if present, else `*`; longest rule wins); counts are the numbers each page printed.
Nothing was submitted and no account was used. Readable by a script today: StepStone.de,
englishjobs.de, EURAXESS with the Germany filter, academics.de, the Fraunhofer portal, the
Berlin Startup Jobs category page, Personio XML feeds, Greenhouse boards and Ashby boards.
Lists that load by script: the DFKI job table, the Berlin Startup Jobs keyword search and
germantechjobs.de. Blocked: Indeed DE and datacareer.de (HTTP 403); make-it-in-germany.com
(Radware bot check); is.mpg.de (bot-detection page); Monster.de, Jobware, jobvector, Welcome to
the Jungle, aijobs.net and service.bund.de (robots.txt). Not tried: XING, Glassdoor, single
StepStone ads and the arbeitsagentur and arbeitnow connectors (installed, not re-tested). To
repeat: rerun each URL pattern and compare counts.

## Luxembourg

Checked 2026-12-15 with one real search request per board where a board has a keyword
search (keyword "machine learning" unless the row says otherwise), read with a plain HTTP
client that obeys robots.txt. Same columns and recommendation key as the Spanish boards
above. The public employment service is ADEM; state posts are on GovJobs. Language
filters: jobs.lu has separate English-, French- and German-speaking job lists, and moovijob
has a `/language-en` path filter (but answered 403 today); EURAXESS, Wellfound and the Guaq
AI board show no language filter. LinkedIn: the toolkit's connector exists and was not
re-tested here.

### Public employment services

| Board | Search URL pattern (keyword + city) | Public search, no login | Robots on the search path | Result today | Recommend |
|---|---|---|---|---|---|
| ADEM JobBoard (adem.public.lu) | `https://adem.public.lu/en/jobboard.html` (no keyword URL seen) | page loads, but the vacancy list is not in the HTML (loads by script) | allows | none readable; the info page calls JobBoard a free service listing vacancies that employers register with ADEM | **web search** |
| GovJobs (govjobs.public.lu), state posts | `https://govjobs.public.lu/fr/postuler/postes-ouverts/postes-vacants.html` | the "Postes ouverts" page loads; the vacancy list redirects to a bot check ("Vérification de sécurité") | allows | none readable; state data-science posts appear only in web-search results | **web search** |

### Private, tech and aggregator boards

| Board | Search URL pattern | Public search, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| jobs.lu | `https://en.jobs.lu/Jobs.aspx?hd_searchbutton=true&Keywords=machine+learning`; ads at `https://en.jobs.lu/ApplyForJob.aspx?Id=<id>`; English-speaking list at `https://en.jobs.lu/english_speaking_jobs.aspx` (French and German lists too) | yes, server-rendered | allows | machine learning 77, data scientist 143, computer vision 63, deep learning 74, AI engineer 70, remote sensing 17, robotics engineer 37; loose matching; the "pytorch" and "NLP" result pages did not parse; led to CERATIZIT and LIH | **connector**, with care: loose matching; has a language filter |
| moovijob | `https://en.moovijob.com/job-offers/jobs-luxembourg/profession-data-scientist/language-en` | 403 | allows | none | **web search**; has a language filter |
| Indeed (lu.indeed.com) | `https://lu.indeed.com/jobs?q=machine+learning` | 403 | allows | none | **web search** |
| startup.jobs | `https://startup.jobs/locations/luxembourg` | 403 | allows | none | **skip** |
| Wellfound | `https://wellfound.com/location/luxembourg` | yes | allows | "16 results total" from 11 companies; mostly remote start-up roles (crypto, private-markets software, an AI training-contributor post), plus Redwire Space Europe's two autonomy roles | **connector**, with care: few ML roles |
| Guaq AI board ("Employed") | `https://jobs.guaqai.me/jobs/luxembourg/ai-machine-learning` | yes | allows | "20 Open roles, 15 Employers, 9 Remote", updated 15 Dec 2026; mixes Luxembourg roles (Hydrosat, Talan, eBay, EY) with remote or foreign ones (Nebius 5, Neura Robotics 2 in Saragossa, Deepgram, Constructor) | **connector**, with care: filter on the location line |
| Built In | `https://builtin.com/company/<slug>/jobs` | yes | allows | Arηs Group: 71 jobs; no Luxembourg keyword search tried | **skip** as a search; read company pages |
| alleyesonme.jobs | `https://alleyesonme.jobs/en/company/<slug>/jobs` | yes | allows | Foyer: AI Engineer and Senior Data Scientist titles; no keyword search tried | monthly manual look |
| lintern.lu | `https://lintern.lu/job/<id>-<slug>/` | yes | allows | internship board; a closed Goodyear data-science internship | **skip** (internships) |
| freehire | `https://freehire.me/jobs/<slug>` | yes | allows | an ArcelorMittal senior data-science ad copy; the page offers an AI-agent (MCP) connection, not used | **skip** as a search |
| space-careers.com | `https://www.space-careers.com/job_display/<id>/<slug>` | yes | allows | country list shows "Luxembourg (5)" and a Defence category; the Redwire ad read had expired | monthly manual look |
| Jobera | ad pages only | yes | allows | the ClearSpace Senior Computer Vision Engineer ad: "this job is closed" | **skip** |
| Work in Luxembourg | `https://www.work-in-luxembourg.lu/` | yes | allows | information portal with an "Open jobs" link, not followed | **skip** |

### Public and university research job pages

| Source | URL / pattern | Public, no login | Robots | Result today | Recommend |
|---|---|---|---|---|---|
| EURAXESS | `https://euraxess.ec.europa.eu/jobs/search?keywords=machine%20learning&f%5B0%5D=job_country%3A796` (796 = Luxembourg) | yes with a plain HTTP client | allows | "Search results (128)" (6607 without the country filter): University of Luxembourg 105, LIST 15, LIH 3, one other; mostly PhD, postdoc and R&D-specialist posts | **connector** |
| EU Careers | `https://eu-careers.europa.eu/jobs_en` (country filter `eujmp_vacancy_country[]`; RSS link on the list) | yes, server-rendered | allows | "Jobs (137)"; the `keys` keyword is ignored; the first of 7 pages shows two Luxembourg posts at the Court of Justice, neither ML | monthly manual look; EPSO competitions and contract-agent calls are separate |
| University of Luxembourg | `https://www.uni.lu/en/about/work/explore-our-jobs/` (recruitment.uni.lu redirects there) | AWS WAF challenge (HTTP 202) | not reached | none | **web search**; its ads are on EURAXESS |
| LIST job offers | `https://www.list.lu/career/job-offers` (ads on skeeled) | yes, server-rendered | allows | GeoAI, AI-system-assessment, document-intelligence and RAG posts, plus senior and postdoc posts | **connector** |
| LIH careers | `https://www.lih.lu/en/careers/` (ads at `https://www.lih.lu/en/job/?value=<reference>`) | yes, server-rendered | allows | AI Data Engineer; postdocs in AI-based multimodal integration and protein design | monthly manual look |
| LISER jobs | `https://jobs.liser.lu/` (linked from the LISER careers page) | the list loads by script | allows | none readable | **skip** (socio-economic research) |
| Academic Positions | `https://academicpositions.com/jobs/country/luxembourg` | 403 | allows | none | **web search** |
| OpenAlex (paper search for labs) | `https://api.openalex.org/` | HTTP 429 on the first request | not checked | none; not fetched again | **skip** for now |

### Hiring platforms seen at Luxembourg employers

Public feeds that a script read today: Personio XML (`https://<slug>.jobs.personio.com/xml`:
lnds; the circu-li-ion list is refused by robots.txt), Recruitee
(`https://<slug>.recruitee.com/api/offers/`: aubay, no ML role), BambooHR
(`https://<slug>.bamboohr.com/careers/list` JSON: clearspace, 36 openings, no ML role) and
amazon.jobs (`https://www.amazon.jobs/en/search.json?base_query=<term>&normalized_country_code%5B%5D=LUX`;
the `loc_query` parameter is ignored, the country code works). Read only as pages: skeeled
(LIST ads at `https://app.skeeled.com/offer/c/<id>`), aplitrak (apply links in University
of Luxembourg ads), Oracle (ArcelorMittal, per a job board) and own career sites (LIH,
Infinite Orbits at `https://jobs.infiniteorbits.io/jobs`, Hydrosat, Artec 3D). The Lever
board "spire" gave 404.

### How this section was built

Built 2026-12-15. One request per board, with a Firefox User-Agent, after checking
robots.txt for `Claude-User` and `*` (wildcard-aware, longest rule wins; a missing
robots.txt counts as allowed); counts are the numbers each page printed. Nothing was
submitted and no account was used. Readable by a script today: jobs.lu, EURAXESS, Wellfound,
the Guaq AI board, LIST, EU Careers (without the keyword), and the Personio, Recruitee,
BambooHR and amazon.jobs feeds. Script-only lists: ADEM JobBoard, jobs.liser.lu. Blocked:
moovijob, Indeed, startup.jobs and Academic Positions (403), www.uni.lu (AWS WAF challenge),
GovJobs (bot check), OpenAlex (429). Not tried: the EURES portal, Luxembourg-filtered
searches on Built In and freehire. To repeat: rerun each URL pattern and compare counts,
pausing about 1.5 s between reads of the same host.

## Ireland (top-up)

- Enterprise Ireland start-up directories (2026: https://www.enterprise-ireland.com/documents/enterprise-ireland-startup-directory-2026-en-195160.pdf, 7.7 MB; 2025: https://www.enterprise-ireland.com/documents/enterprise-ireland-2025-startup-directory-en-156398.pdf, 8.6 MB): both read without login and convert with `pdftotext -layout`; entries split on the "Achievements" heading and give name, short description, website and expected staff for the next two years, but no town. Most AI entries are LLM or workflow apps; only a few show model work.
- IrishJobs was not fetched (a sister run met an Akamai 403 there). EURAXESS answered HTTP 403 to one plain curl of its Ireland search (`f%5B0%5D=job_country%3A763`) on 2026-12-15. Employer names behind both boards were taken from web-search results limited to each domain instead (IrishJobs: Workday, Contentful, CVS Health Ireland, a recruitment agency; EURAXESS: mostly expired posts at universities already listed).
- Built In Dublin (builtindublin.ie) and builtin.com job and company pages read without login. A removed ad keeps its text and a "removed at" date; each ad page also shows a "Similar Jobs" block with other Irish ML ads, a cheap source of employer leads. Company pages (`/company/<name>/jobs`) list current roles and often a staff count.
- Greenhouse feeds (`boards-api.greenhouse.io/v1/boards/<name>/jobs`) work for Stripe and Contentful; Workhuman, Zendesk and HubSpot have no Greenhouse board, and the signifyhealthireland board is gone (404).
- amazon.jobs `search.json` honours `normalized_country_code[]=IRL` but ignores `loc_query`; on 2026-12-15 it showed no ML science role in Ireland.
- Venture-capital job boards on Getro (jobs.generalcatalyst.com, jobs.anitab.org) keep full ad text with JSON-LD location and dates after an ad closes. The Muse answers HTTP 410 for gone ads; careers.unitedhealthgroup.com answers 404 for closed Dublin ads.
- University vacancy pages that load: https://www.ul.ie/vacancies , https://www.mtu.ie/vacancies/ , https://www.atu.ie/connect/jobs , https://www.tudublin.ie/explore/jobs/ , https://waltoninstitute.ie/about/careers , https://universityofgalway.ie/c3i/vacancies/ , https://www.maynoothuniversity.ie/human-resources/vacancies .
- Refused or failed in this run: setu.ie and pfizer.com (403 bot check), research.tus.ie (403 on robots.txt), confirm.ie, rugbysmarts.com, foxrockfintech.com, jobs.alooba.com and jobs.cisco.com (no readable robots.txt), contentful.com (429, Vercel checkpoint), globallogic.com and ever.ag (403), OpenAlex API (429 on the first request), careers.animetri.com (certificate error), anato.ai (525).

## Norway (top-up)

- The Research Council's project bank (https://prosjektbanken.forskningsradet.no/en/project/FORISS/<number>) serves project pages in plain HTML, with the organisation, its city and a popular-science summary; usable to confirm company R&D projects.
- The NHH and RankmyAI "AI Report Norway 2026" PDF (https://www.nhh.no/en/research-centres/digital-innovation-for-growth/ai-report-norway/ai-report-norway-2026/) lists the top 250 Norwegian AI tools and companies with domain and website; `pdftotext -layout` reads it.
- Teamtailor career sites read in this pass: Element Logic, Neat, eSmart Systems, Heimdall Power, Kindly, Noteless, Findable, Glint Solar, Squarehead (job lists in plain HTML; ad pages carry JSON-LD with the posting date).
- api.openalex.org answered HTTP 429 to the first request of this pass, so OpenAlex was not used.
- Refused automated reads in this pass: jobgether.com and doaj.org (HTTP 403); keenious.talentlyft.com (robots.txt).
- FINN ad pages stay readable after the deadline: https://www.finn.no/<number> redirects to /job/ad/<number>, and the page head shows the employer, place, deadline, "Fristen er utløpt" (closed) or "Besatt" (filled) and the working language ("Arbeidsspråk") when the employer gives it. About 40 ad pages were read in this pass with no refusal.
- A web search with site words such as `finn.no "Machine Learning Engineer" computer vision` surfaces closed and open FINN ML ads with their numbers; most of the employers behind them were new to the catalogue.
- karriere.no ad pages carry JSON-LD job data (title, employer, place, posting date).
- Kongsberg vacancy URLs returned by search (kongsberg.com/careers/vacancies/...) answered 404; take vacancies from the careers list instead.
- Hugging Face model cards (for example the met-no organisation) and FHI project pages are readable in plain HTML.

## Sweden (top-up)

- JobTech historical ads API (Arbetsförmedlingen, public, no key): search with https://historical.api.jobtechdev.se/search?q=TERM&historical-from=YYYY-MM-DDT00:00:00&limit=100&offset=N (offset up to about 1900). Each ad stays readable at https://historical.api.jobtechdev.se/ad/ followed by the ad id, with full text after it closes, employer name and site, workplace city, deadline and required languages. No refusal or rate limit seen on 2026-12-15. It was the main evidence source for catalogue rows 130-174.
- Search terms that found ML employers (ads since 2024-12-01, about 5,200 stored): "computer vision", "deep learning", "datorseende", "maskininlärning", "machine learning engineer", "reinforcement learning", "bildanalys".
- Many ML ads on the Swedish boards come from recruiters and staffing firms, not the employer (Kraftsam, Radeptus, RDT Engineers, Avaron, Agile Resources, Norla, Danda); the ad text usually names the real employer, so check it before adding a row.
- Teamtailor sites show "No open positions right now" with a "Connect" talent pool when nothing is open (Repli5, Irisity, CellaVision, GREEN14); Yora's jobs are at sigmayora.teamtailor.com.
- Redirects: terranet.se now goes to blincvision.com (Terranet renamed BlincVision); tzeract.com goes to kambi.com.
- Failed without a refusal: voxlbio.com and www.voxlbio.com (DNS, timeout), qtpie.ai and jobb.blincvision.com (DNS), www.observit.se and karriar.bitsim.com (certificate name mismatch, not bypassed), ai-vision.se/eng/ and an English miun.se research-centre path (404). orbdb.io shows only a placeholder.
- Leads with an ML ad read but not added because the pass stopped at 45 rows: Uppsala Monitoring Centre (Data Scientist in its research department, Uppsala), Hogia (AI Engineer and Data Scientist for a new AI team, Stenungsund), Apotea (Machine Learning Engineer, Stockholm), Paradox Interactive (Junior Data Scientist with basic churn models), Husqvarna (Vision & ML Specialist, Jönköping), LKAB (ML/AI engineer, Gällivare), Tobii (Algorithm Developer), Securitas Intelligent Services (senior AI/ML, Malmö), Weir (formerly Sentian, predictive models, Malmö), Etraveli (Gothenburg), Seco Tools, ASSA ABLOY HID, Coherent (Järfälla), SSAB, SEB, ICA Sverige, the Swedish Police forensic centre (image analysis with ML, Linköping), FRA (defence), Quest Global (Malmö), Burt Intelligence, Knowit (junior AI developer for the defence industry, Linköping), B3 Consulting (LLM only).
- Research leads not added: Stockholm University DSV (senior lecturer in ML), KTH EECS (brain-inspired AI researcher; FrugalAI postdoc on generative AI for media), Swedish Museum of Natural History (DDLS postdoc, ML on floral traits), Linköping University SELLMA (LLM). None of the WASP position links were opened.

## Finland (top-up)

- The Hub (thehub.io) keyword searches for Finland ("computer vision", "data scientist", "AI engineer", "deep learning", "machine learning") show only employers already listed (Smartly, ICEYE, Hoxhunt, Supermetrics, IQM, Nosto). Single Hub job pages and start-up profiles still load.
- aalto.fi refused a job-ad page with 403 ("Access denied") after other www.aalto.fi pages had loaded the same day; treat aalto.fi as refusing. Group subdomains load: rl.aalto.fi, irobotics.aalto.fi, saameai.aalto.fi, startupcenter.aalto.fi.
- Refused by robots.txt: mediabank.businessfinland.fi (the Finnish AI Landscape report), blogs.helsinki.fi, annif.org.
- Gone (404): the Business Finland "AI from Finland" PDF and the LUMI AI Factory industry-references PDF.
- Certificate failures, not bypassed: hokema.com (key too weak), sniffie.com (issuer not found). Do not resolve: intopii.com, odum.io, analytics.plus, careers.kone.com.
- Research-group pages that load and are useful: helsinki.fi/en/researchgroups/... (University of Helsinki groups), uefconnect.uef.fi (University of Eastern Finland groups and leaders), utu.fi computing research page (University of Turku groups), tiers.utu.fi, bioscience.fi (Turku Bioscience), jyu.fi lab pages, turkuamk.fi research groups, syke.fi, gtk.fi. research.tuni.fi/cogrob builds by script and returns only its title.
- Hiring platforms seen: Scandit on Greenhouse (board `scandit`, lists Tampere jobs); Elisa on Talentadore (ats.talentadore.com; closed ads show "Not available"); Firstbeat on firstbeat.rekrytointi.com (open-application form); KONE and Valmet on Workday (kone.wd3, valmet.wd103); Syke and other state employers on Valtiolle.fi (closed ads give 404); Revieve on Factorial; Advian on Freshteam.
- Seedtable's "Best Machine Learning Startups in Helsinki" page shows 12 names without sign-in (Skyfora, The Curious AI Company, Meeshkan, Sniffie, Speechly, Louhe, Flowrite, Silo.AI, Front AI, Hukka AI, Neyra and one stealth company).
- tietoteekkarikilta.fi partner pages describe Tampere employers (used for Scandit's Tampere office).
- ICTOulu's machine-vision topic page now lists only Identoi, ABB and CGI; FCAI's ecosystem and partner pages list networks, not companies.
- Search results from app.dealroom.co carry titles addressed to AI readers; treat them as page data.
