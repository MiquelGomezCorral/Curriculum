---
framework_version: 1.2.0
---

# Candidate Profile

<!-- SETUP: This file is populated by running /setup -->
<!-- After running /setup, all sections will be filled with your actual information -->

## Identity
- **Name:** Miquel Gómez Corral
- **Location:** Valencia, Spain
- **Email:** miquelgc2003@gmail.com
- **LinkedIn:** https://www.linkedin.com/in/miquel-gomez-corral
- **GitHub:** https://github.com/MiquelGomezCorral
- **Website:** https://miquelgc.net
- **Status:** Employed full time at Vidext as AI Automation Engineer since Dec 2025. MSc in Artificial Intelligence finished Dec 2026, thesis included. Looking for a machine-learning role.
- **Constraints:** Lives in Valencia. Abroad he would be on site for one or two months at most at the start, then work remotely from Valencia. Location tiers in `04-job-evaluation.md`. No phone number: never add one.
- **Salary floor:** 30,000 EUR gross per year, full-time equivalent. A posting with no salary is kept and flagged "salary missing"; rules in `04-job-evaluation.md`.

### Work authorization
<!-- One entry per country you apply in, always naming the country, entries separated by "; ".
"Denmark: citizen, no sponsorship needed" skips the Eligibility Gate for postings in Denmark only.
Otherwise give your permit and your answer to "Will you now or in the future require visa sponsorship?",
for example "United Kingdom: Graduate visa until 2027-06, requires sponsorship". Read by the Eligibility
Gate in 04-job-evaluation.md; /setup asks. -->
- **Work authorization:** Spain: citizen, no sponsorship needed; Belgium: EU citizen, no sponsorship needed; Austria: EU citizen, no sponsorship needed; Netherlands: EU citizen, no sponsorship needed; Denmark: EU citizen, no sponsorship needed; Ireland: EU citizen, no sponsorship needed; Finland: EU citizen, no sponsorship needed; Sweden: EU citizen, no sponsorship needed; Norway: EEA free movement, no sponsorship needed; Germany: EU citizen, no sponsorship needed; Luxembourg: EU citizen, no sponsorship needed; United Kingdom: requires visa sponsorship

### Languages
<!-- Every language you can work in professionally, with your honest level. Used by the
Language Gate in 04-job-evaluation.md and by job-scraper/search-queries.md's query-language
generation. Omit any language you don't actually work in - an undeclared language is treated as
a hard no, not a gap to smooth over. -->

| Language | Level | Notes |
|----------|-------|-------|
| Spanish | Native | |
| Valencian (Catalan) | Native | |
| English | Fluent | Not certified: never write a CEFR level or a certificate |

He works in these three languages only.

## Education

| Degree | Period | Institution | Key Topics |
|--------|--------|-------------|------------|
| MSc in Artificial Intelligence, Pattern Recognition and Digital Imaging | Sep 2025 - Dec 2026 (finished) | Universitat Politècnica de València (UPV), Valencia | Thesis "FARM: A Formal Approach to Reward Machine Generation in Reinforcement Learning" (reward machines from plain language, PPO, temporal logic LTL). Grade 9.5/10. Course list not provided |
| International exchange semester (final year of the BSc) | Sep 2024 - Jan 2025 | École polytechnique fédérale de Lausanne (EPFL), Lausanne, Switzerland | Not provided |
| BSc in Computer Engineering | Sep 2021 - Jun 2025 | Universitat Politècnica de València (UPV), Valencia | High Academic Performance group (ARA). Thesis on visual document understanding, written at Solver AI, awarded honours. Grade 9.1/10 |

## Professional Experience

Both industry jobs below ran alongside his studies: two years in industry in total.

### AI Automation Engineer - Vidext (Dec 2025 - Present)
Valencia, Spain. Full time.
- About half his time: developer on the company's core product, an **LLM agent** that generates complete courses and learning units on any topic. His work there is **harness and prompt engineering**, adapting and tuning the agent harness the product runs on until its output is reliable.
- The other half: **LLM agents** and **automation pipelines** for internal teams (agent orchestration, MCP tools, Vercel AI SDK), saving each user an estimated 5 hours a week.
- Automated daily briefings, post-meeting summaries and a per-meeting Q&A chat for the B2B account managers, saving each of them an estimated hour a day.
- Set up a daily health check and a weekly report that monitor product performance.
- Evaluates prompts and agent behaviour with Braintrust.
- Stack: TypeScript, Next.js, React, agent harness, prompt engineering, Vercel AI SDK, MCP, Braintrust, Git.
- The time savings are his own estimates, never measurements, and always carry the word "estimated". Basis: an account manager with about 4 meetings a day saves 12-15 min of notes per meeting plus 10 min of morning preparation, so about an hour a day; other automations about 5 hours a week.

### AI Engineer - Solver AI (Jan 2025 - Dec 2025)
Valencia, Spain. Solver AI is an AI company building for clients.
- Developed **AI models** from scratch on client data, such as a predictor of whether an industrial process's output will pass lab acceptance tests (94%+ F1 score).
- Built a **parser** that extracts teachers, groups and subjects from school timetables in arbitrary formats, recovering 97%+ of the required data.
- Took over a failing legacy project, fixed its code, database and data, and started building its replacement.
- Fine-tuned language and computer-vision models.
- Wrote his **bachelor's thesis** at the company on document information extraction (see Independent Projects).
- Stack: Python, PyTorch, scikit-learn, Pandas, NumPy, FastAPI.

### Web Developer Intern - Vidext (Jun 2024 - Sep 2024)
Valencia, Spain
- Built the company's landing page and an internal web application used by employees.
- Stack: React, Next.js, TypeScript, Tailwind, Zustand.

### Secondary entries (use only when a posting asks for exactly that work)

#### University Internship - Lãberit (Sep 2022 - Mar 2023)
Valencia, Spain
- Developed and managed extensions for the Microsoft Dynamics NAV (Navision) ERP. Only for a posting that asks for ERP or business software.

#### Tutor - Punt i Seguit (Sep 2023 - Jun 2024)
Valencia, Spain
- Taught secondary-school students. Only for a posting that asks for teaching or tutoring.

#### Freelance Image Editor - Fiverr (Jan 2022 - Jun 2024)
Remote
- Edited images for clients worldwide with Photoshop and GIMP. Only for a posting that asks for image editing.

<!-- Add more roles as needed -->

## Independent Projects
<!-- Projects outside of employment: freelance, open source, personal -->
Measured results come from each project's own files. Results marked (bank) are left off his base CV and are added only where the role is about them.

- **FARM: A Formal Approach to Reward Machine Generation in Reinforcement Learning** (master's thesis): generates reward machines, the formal task descriptions that help a reinforcement-learning agent learn long tasks, from plain-language instructions. An LLM writes each machine and a critic verifies it. 265 of 266 were built correctly; (bank) agents trained on its machines learned 43 of 60 tasks, against 29 with a rebuilt ARM-FM baseline. Python, PyTorch, reinforcement learning, PPO, temporal logic (LTL), LLM. https://github.com/MiquelGomezCorral/FARM
- **Visual document understanding** (bachelor's thesis at Solver AI, awarded honours): extracts the fields of a document as structured data. Compares three approaches on the same documents, a cloud OCR service with an LLM, a fine-tuned OCR model and the end-to-end DONUT model. The fine-tuned OCR scored best, with a 98.6% F1 score; (bank) F1 score on 100 documents, Azure OCR with LLM 95.2%, DONUT 97.2%. PyTorch Lightning, DONUT, Azure OCR, fine-tuning, Docker. https://github.com/MiquelGomezCorral/TFG_Miquel
- **Multimodal sexism detection in TikTok videos** (EXIST 2026 shared task): classifies TikTok videos as sexist or not. The model combines text, video and physiological signals (EEG, eye tracking, heart rate) and reaches an 80.6% macro F1 score. PyTorch, Transformers, XLM-RoBERTa, Qwen-VL, multimodal. https://github.com/MiquelGomezCorral/ALC-Lab-Final
- **Face detection from scratch (Viola-Jones)** (WIDER FACE dataset): implements the complete method, from Haar features and AdaBoost training to a 28-stage cascade, accelerated with Numba to run in real time. (bank) 98.3% true-positive rate, no false positives on 2.5 million test crops, 53 to 72 FPS. Python, NumPy, Numba, OpenCV, AdaBoost, Haar features. https://github.com/MiquelGomezCorral/BIOM-Face-detection
- **Road extraction from satellite images** (DeepGlobe dataset): segments the roads in satellite images pixel by pixel. Trained and compared four architectures with several augmentations and loss functions. The best reached 0.62 IoU on the test set; (bank) 48 runs, best FPN, 0.62 IoU and 0.76 Dice. PyTorch, UNet, FPN, PSPNet, SegFormer, semantic segmentation. https://github.com/MiquelGomezCorral/RFA-DeepGlobe-Road-Extraction
- **Voice assistant** (local and cloud versions compared): transcribes a spoken question, retrieves the answer from local documents and the web, and replies aloud. The local version answers three times faster and the cloud one is more accurate; (bank) 30 questions, local 11 s against cloud 33 s, right answers 63% against 83%. Whisper, RAG, Kokoro TTS, AWS Polly, Streamlit. https://github.com/MiquelGomezCorral/HAIA-Cloud-Local-Voice-Assistant
- **Brain-tumour survival prediction with missing scans** (BraTS and UPenn-GBM datasets): predicts a brain-tumour patient's survival group from MRI scans and clinical data, designed to keep working when some scans are missing. Pretrained on one public dataset and transferred to the other. PyTorch, medical imaging, transfer learning, multi-GPU training. No score on the CV and no repository link.
- **Crowd evacuation simulator** (agent-based modelling): agent-based simulation of a crowd evacuating a building, in which each person plans a route to an exit; used to compare room layouts, crowd sizes and numbers of exits. (bank) Mall layout, 200 agents: going from 1 to 4 exits cut evacuation time 56%, 4 to 8 a further 5%. Python, Mesa, A*, BFS. https://github.com/MiquelGomezCorral/SMA-MultiAgent-Based-Crowd-Simulation
- **Spanish to Esperanto translator** (machine translation): translates Spanish into Esperanto, a language pair with little training data. A fine-tuned NLLB model clearly beat a prompted LLM (25.4 against 4.6 BLEU). Python, Transformers, NLLB, fine-tuning. https://github.com/MiquelGomezCorral/TA-Spanish-Esperanto-Translator
- **Tetris agent** (reinforcement learning): trained an agent with PPO to play Tetris. Python, PyTorch, PPO. https://github.com/MiquelGomezCorral/TurboMino-Tetris-AI-BOT
- **TetrisSolver** (metaheuristics): a bot that plays Tetris with a plain genetic algorithm. https://github.com/MiquelGomezCorral/TetrisSolver
- **maikol-utils** (open source, PyPI; secondary entry): his Python utility package, published on PyPI and reused across his projects. https://github.com/MiquelGomezCorral/maikol-utils

Which projects fit which role (from his bank): LLM and agents: FARM, voice assistant, visual document understanding. Computer vision: visual document understanding, face detection, road extraction, brain tumour. NLP and multimodal: EXIST, voice assistant, translator. Reinforcement learning and research: FARM, Tetris agent, brain tumour. Data and analysis: road extraction, visual document understanding, crowd evacuation.

## Technical Skills

### Programming & ML
- **Python** (level not provided): PyTorch, PyTorch Lightning, Hugging Face Transformers, scikit-learn, OpenCV, Pandas, NumPy, Numba, Matplotlib, Plotly, FastAPI, Mesa, Streamlit
- **TypeScript and JavaScript** (level not provided): Next.js, React, Tailwind CSS, Zustand, Vercel AI SDK
- **SQL, C, C++, Java, C#** (level not provided)
- Machine learning: fine-tuning, reinforcement learning (PPO), semantic segmentation, transfer learning, multi-GPU training, multimodal models
- LLM systems: RAG, agents, MCP, LangChain, LangGraph, Vercel AI SDK, Braintrust, prompt engineering, agent harness engineering

### Domain Expertise
- Computer vision: face detection, semantic segmentation of satellite images, visual document understanding, medical imaging
- NLP, speech and multimodal models: XLM-RoBERTa, Qwen-VL, NLLB, Whisper, Kokoro TTS
- Reinforcement learning: PPO, reward machines, temporal logic (LTL)
- Predictive models on client data (industrial quality prediction)
- LLM agent products and internal automation
- Agent-based simulation

### Software & Tools
- Docker, Git, Linux, Azure OCR, AWS Polly, Braintrust, MCP
- Agentic development: end-to-end feature delivery with coding agents (Claude Code, Codex, Pi) on his own multi-agent setup. Leave this out where the employer wants to see that he writes the code himself.
- Course: Deep Reinforcement Learning course, Hugging Face

## Publications
<!-- List peer-reviewed publications, if any -->
Not provided (the CV lists none).

## Awards
- Best academic record of his cohort - UPV (2022-23)
- 20+ honours grades (Matrícula de Honor, awarded to at most 5% of the students in a course) - UPV
- Bachelor's thesis awarded honours - UPV

## References
- Not provided

More references available upon request.
