# Professional Licensing & Post-Grad Exam Workflows (FE/PE, Actuarial Exam P/FM, MCAT)

Candidates studying independently for the **NCEES FE / PE Engineering Exams**, **SOA / CAS Actuarial Exams (Exam P, Exam FM, FAM)**, or **MCAT Chemical & Physical Foundations** face a distinct problem loop compared to undergraduate lectures:

1. **High volume of timed handwritten derivations** (500–1,500 worked problems over 2–4 months) done solo after work without a TA or office hours.
2. **Strict formula-sheet / reference constraints** (e.g., matching the exact notation and permitted formulas in the *NCEES FE Reference Handbook*, SOA distribution tables, or MCAT mental-math approximations).
3. **Spoiler fatigue:** Asking a generic AI chatbot *"How do I solve this?"* dumps a 30-line solution, ruining retrieval practice when the candidate only dropped a unit conversion (`kPa` vs `MPa`, `rpm` to `rad/s`) or misapplied force-of-interest bounds on line 3.

---

## 1. The Anti-Spoiler Exam-Prep Prompt Protocol

Pair the [`socratic-handwriting-tutor`](../skills/socratic-handwriting-tutor/SKILL.md) skill with an exam-specific constraint block at the top of your ChatGPT or Claude session:

### NCEES FE / PE Engineering Prompt
> "Check my handwritten work using a hint-first exam protocol. Identify ONLY the **first** line where an equation, boundary condition, sign convention, or SI/USCS unit conversion diverges from standard NCEES FE Reference Handbook conventions. Do NOT write out the rest of the solution—ask me one diagnostic question about that line and wait for me to revise my handwriting."

### Actuarial Exam P / Exam FM Prompt
> "Inspect my handwritten derivation step by step. Flag ONLY the **first** line with an invalid support boundary, independence assumption, Jacobian/transformation term, or annuity timing mismatch (immediate vs. due, force of interest $\delta$). Give a one-sentence non-spoiler hint so I can fix the ink myself and ask you to re-verify."

### MCAT Chemical & Physical Foundations Prompt
> "Review my handwritten setup and dimensional analysis. Point out ONLY the **first** wrong exponent, log approximation, sign convention (lenses/mirrors, electrochemistry, thermodynamics), or unit step without revealing the final numerical choice."

---

## 2. Zero-Screenshot Iterative Rechecks on iPad

When working 20–30 practice derivations in an evening session on an iPad with Apple Pencil:

- **Screenshot workflow (Goodnotes, Notability, Apple Notes):** Screenshot your scratchpad → upload → get first-line hint → fix line 3 → screenshot and upload again.
- **Zero-screenshot MCP workflow ([InkDraft for iPad](https://inkdraft.org)):** Keep your scratchpad document open in InkDraft (free local Apple Pencil notebook on iPadOS 18+; optional Cloud sync & read-only MCP connector is $11.99/yr US after a 1-week trial). Connect [ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae34d8caa948191816c18e00c6b4457) or [Claude](https://claude.ai/directory/inkdraft) once:
  1. Write your attempt on your iPad and wait ~1–2 seconds for **Synced**.
  2. Ask: *"Check my page—where is my first wrong step?"* (the assistant fetches the rendered page PNG directly).
  3. Erase/fix the step in Apple Pencil ink, wait for **Synced**, and ask: *"Did my fix resolve it?"* (`get_document_changes` fetches only the modified page).

---

## 3. Turning Missed Problems into an Anki "Error-Log" Deck

High-scoring FE, Exam P/FM, and MCAT candidates keep an **Error Log** of *traps they personally fell into* rather than generic textbook definitions. Use [`scripts/study_export.py`](../scripts/study_export.py) to convert your AI session summary straight into Obsidian + MathJax-ready Anki flashcards:

```bash
python scripts/study_export.py examples/exam-prep-session.json --out-dir out/
```

This creates:
- `out/fe-fluid-mechanics-actuarial-traps.md` — structured error-log note with exact line-level mistake callouts.
- `out/fe-fluid-mechanics-actuarial-traps-anki.tsv` — Anki TSV flashcards testing the specific unit/boundary trap so you never repeat it on exam day.
