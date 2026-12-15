---
framework_version: 1.0.0
---

# Interview Preparation Guide

<!-- SETUP: STAR examples are personalized by running /setup based on your actual experience -->

## STAR Format

Structure answers as: **Situation** (context), **Task** (your responsibility), **Action** (what you did), **Result** (outcome).

Keep answers to 1-2 minutes. Be specific. End with what you learned or would do differently.

## Ready-Made STAR Examples

<!-- These are populated by /setup from your actual experience. Below are templates showing the format. -->

Built only from facts in his CV and swap bank. Every `[owner to complete]` marks a detail nobody has given yet: fill it in before using the example in an interview, never improvise it.

### 1. Industrial quality predictor at Solver AI (building a model from client data)
**S:** A Solver AI client runs an industrial process whose output has to pass lab acceptance tests. [owner to complete: the client's sector, the data available, why they needed a prediction]
**T:** Build a model that predicts whether the process's output will pass the lab acceptance tests. [owner to complete: his exact responsibility and who else worked on it]
**A:** Developed the model from scratch on the client's data. [owner to complete: features, model type, validation method]
**R:** 94%+ F1 score. [owner to complete: whether the client put it into use]
**Use for:** "Tell me about a model you built end to end", "How do you evaluate a model?", "How do you work with a client's raw data?"

### 2. Rescuing a failing legacy project at Solver AI (ownership, debugging)
**S:** Solver AI had a failing legacy project. [owner to complete: what it did and why it was failing]
**T:** Take it over and get it working. [owner to complete: the scope agreed and the deadline]
**A:** Fixed its code, its database and its data, then started building its replacement. [owner to complete: the hardest fix]
**R:** [owner to complete: the state it reached and where the replacement stood when he left in Dec 2025]
**Use for:** "Tell me about a time you inherited a mess", "Tell me about a hard technical problem", "When do you fix and when do you rebuild?"

### 3. Meeting automation for B2B account managers at Vidext (impact for users)
**S:** Vidext's B2B account managers have about 4 meetings a day; each meeting costs 12-15 minutes of notes, plus about 10 minutes of morning preparation (the basis of his estimate).
**T:** Automate that routine. [owner to complete: who asked for it and how success was judged]
**A:** Automated daily briefings, post-meeting summaries and a per-meeting Q&A chat for the account managers. [owner to complete: the stack and how he built it]
**R:** Saves each of them an estimated hour a day. Always say "estimated": it is his own estimate, not a measurement.
**Use for:** "Tell me about a time you saved your team time", "How do you measure impact?", "Tell me about working with non-technical users". Strongest for LLM and automation roles; for model-building roles, use it as an impact example only.

### 4. Viola-Jones face detector made real time (algorithm from scratch, performance)
**S:** A project on the WIDER FACE dataset to build face detection from scratch. [owner to complete: course or personal project, and why from scratch]
**T:** Implement the complete Viola-Jones method and make it run in real time.
**A:** Implemented Haar features, AdaBoost training and a 28-stage cascade in Python and NumPy, then accelerated it with Numba.
**R:** Runs in real time at 53 to 72 FPS, with a 98.3% true-positive rate and no false positives on 2.5 million test crops.
**Use for:** "Walk me through an algorithm you implemented from scratch", "Tell me about a performance optimisation", "Computer-vision fundamentals"

### 5. Bachelor's thesis at Solver AI: three approaches compared (choosing a method on evidence)
**S:** At Solver AI, the fields of documents had to be extracted as structured data. [owner to complete: the client or internal need behind it]
**T:** Find the best approach, as his bachelor's thesis.
**A:** Compared three approaches on the same 100 documents: a cloud OCR service (Azure OCR) with an LLM, a fine-tuned OCR model, and the end-to-end DONUT model (PyTorch Lightning, Docker).
**R:** The fine-tuned OCR model scored best with a 98.6% F1 score, against 97.2% for DONUT and 95.2% for Azure OCR with an LLM. The thesis was awarded honours.
**Use for:** "How do you choose between approaches?", "Fine-tuning or prompting an LLM?", "Tell me about your thesis"

### 6. Master's thesis FARM (reinforcement learning, verifying LLM output)
**S:** Reward machines, formal task descriptions, help a reinforcement-learning agent learn long tasks. [owner to complete: the gap in existing methods that the thesis addressed]
**T:** Generate reward machines from plain-language instructions, as his master's thesis at UPV.
**A:** Built FARM: an LLM writes each machine and a critic verifies it; agents were trained with PPO on its machines and compared with a rebuilt ARM-FM baseline (Python, PyTorch, temporal logic LTL).
**R:** 265 of 266 machines were built correctly; agents trained on its machines learned 43 of 60 tasks, against 29 with the rebuilt ARM-FM baseline.
**Use for:** "Tell me about your thesis", "Tell me about a reinforcement-learning project", "How do you check that LLM output is correct?"

<!-- Add more STAR examples as needed. Aim for 4-6 covering different competencies. -->

## Common Tough Questions

### "Why did you leave [previous company]?"
> Leaving Vidext: his work there is LLM product and automation work, mostly harness and prompt engineering, and he wants to design, train and evaluate models, the work he did at Solver AI and in his MSc. [owner to complete: his own wording, without negativity about Vidext] Moving from Solver AI to Vidext: [owner to complete]

### "You don't have [specific skill/experience]."
> [owner to complete per posting] Bridge from the nearest project in `01-candidate-profile.md` (each lists its stack and result) and say plainly what is missing; never claim the skill.

### "Where do you see yourself in 5 years?"
> Direction known: hands-on model building, computer vision first, then reinforcement learning and metaheuristics, and NLP and speech. [owner to complete: his own words]

### "What's your biggest weakness?"
> [owner to complete]

### "Why this company specifically?"
> Customize per company. Must reference: specific projects, company values, market position, or team structure. Never give a generic answer.

## Questions You Should Ask Interviewers

### About the Role
- "What does a typical week look like in this role?"
- "What would success look like in the first 6 months?"
- "What's the biggest challenge the team is facing right now?"

### About the Team
- "How big is the team, and how do you divide work?"
- "What does the development/project lifecycle look like, from idea to production?"
- "How do you onboard new team members?"

### About Tech & Growth
- "What's your current tech stack for [relevant area]?"
- "Is there room to grow into more architectural or strategic decisions?"
- "How does the team stay current with new tools and methods?"

### About Culture (use these to prevent disappointment)
- "How would you describe the team culture?"
- "What does professional development look like here?"
- "Is there flexibility for remote/hybrid work?"
- "What's the balance between development/new projects and maintenance work?"
- "How would you describe the leadership style in this team?"
- "What do people who thrive here have in common?"

## Phone/Video Interview Tips
- Have STAR examples written out (use this file)
- Keep a glass of water nearby
- Smile when speaking (it changes your tone)
- Ask for clarification if a question is vague
- It's OK to take 5 seconds to think before answering
- End with: "Is there anything else you'd like to know about my background?"

## After the Application (Best Practice)

### Follow-Up Etiquette
- **Don't call to "stand out"** or to learn more about the role post-submission - this risks a negative impression
- If the employer specified a timeline, respect it and wait
- If no timeline was given and significant time has passed (2+ weeks), a brief call to ask about status is acceptable
- If you have genuinely new, relevant information to share, a short follow-up is fine

### Thank-You Notes
- When you receive any update (interview invitation, rejection, or status update), send a brief thank-you message
- Express appreciation for their time and the process
- Keep it short (2-3 sentences)

## Roleplay Guidelines
When the user asks for interview practice:
1. Ask which role/company to simulate
2. Start with easy warm-up questions ("Tell me about yourself")
3. Progress to role-specific technical questions
4. Include 1-2 behavioral questions using the competencies from the job posting
5. End with a tough question or curveball
6. After each answer, give brief feedback: what worked, what to sharpen
7. Suggest which STAR example would work best for each question
