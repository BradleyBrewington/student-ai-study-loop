# 5-Minute Pre-Tutor Queue Triage for University Math & STEM Learning Centers

Drop-in university **Mathematics, Statistics, Physics, and Engineering Learning Centers** often face peak-hour wait queues of 20–40 minutes while paid peer tutors spend half of a 10-minute table visit hunting down a dropped negative sign, parenthesis error, or unit slip on line 2 of a student's iPad scratchpad.

At the same time, tutoring directors want to avoid generic chatbot usage that **spoils the entire homework solution** or undermines academic integrity.

This open-source **Pre-Tutor Queue Triage** workflow gives drop-in students a structured, non-spoiler self-check while they wait in the queue—so either:
1. They catch a mechanical arithmetic/sign slip themselves and keep moving, **or**
2. When the human peer tutor arrives, both student and tutor immediately look at the exact line where the **conceptual** misunderstanding starts.

---

## How the 3-Step Queue Triage Works (Works with Screenshots or Live Sync)

### Step 1: Student Writes Their Attempt Before Entering the Queue
The workflow requires an existing handwritten attempt (at least 2–3 steps or a labeled free-body/circuit diagram). Blank-page problem prompts are rejected by the Socratic tutor skill.

### Step 2: Run the Non-Spoiler First-Line Check While Waiting
Using the open-source [`socratic-handwriting-tutor`](../skills/socratic-handwriting-tutor/SKILL.md) instructions (or pasting the 3-sentence prompt below into ChatGPT or Claude alongside their page):

> **Pre-Tutor Queue Prompt (Copy-Paste):**
> *"I am waiting for a human peer tutor at my university learning center. Read my handwritten attempt and identify ONLY the first line number where an algebraic, sign, unit, or setup assumption goes off track, or tell me if every written line so far is valid and state what concept comes next. Do NOT solve the problem or write corrected equations—give me one short hint question so I can try fixing that line before my tutor arrives."*

- **With any tablet/paper app:** Take one photo or screenshot of the page and paste the prompt above.
- **With [InkDraft for iPad](https://inkdraft.org) (iPadOS 18+ + Apple Pencil):** Open the scratchpad in InkDraft (free local writing/PDF notebook; optional $11.99/yr Cloud connector after a 1-week trial) so a connected ChatGPT or Claude chat reads the page directly—and after the student revises the flagged line in ink, re-verifies the updated page without another screenshot.

### Step 3: Hand Off to the Human Peer Tutor
If the student is still stuck after revising the flagged line, they show their human tutor:
- Their original and revised handwritten lines, and
- Which step still doesn't make conceptual sense.

The peer tutor spends 100% of the table visit teaching the underlying theorem, boundary condition, or physical intuition instead of auditing arithmetic.

---

## Academic-Integrity Guardrails Built into the Skill

- **No full-solution generation:** [`skills/socratic-handwriting-tutor/SKILL.md`](../skills/socratic-handwriting-tutor/SKILL.md) explicitly forbids outputting the final answer or multi-step derivations on initial inspection.
- **Ambiguity honesty:** When handwriting is cramped or ambiguous (e.g., `z` vs `2`, `t` vs `+`), the prompt instructs the assistant to ask the student what symbol they wrote rather than guessing.
- **Zero student data retention in this toolkit:** All prompts and scripts in this MIT-licensed repository run locally or in the student's own AI session with no third-party tracking.
