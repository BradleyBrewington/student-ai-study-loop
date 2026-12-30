# Assistive Technology Guide: iPad Handwriting to Clean LaTeX & Study Notes (Dysgraphia & Motor Accommodations in STEM)

University STEM students with **dysgraphia, dyspraxia, fine-motor accommodations, or executive-function / visual-tracking challenges** often hit a double bind in math, physics, chemistry, and engineering courses:

1. **Typing raw LaTeX live is high-friction:** Matching nested `\frac{\sqrt{x^2 + 1}}{2x}` braces on a keyboard introduces heavy cognitive and motor load compared to writing large, spaced-out equations with an Apple Pencil on an iPad (zoomed in 200–400%).
2. **Rough or large handwriting breaks rigid OCR:** When a student writes fast, uneven, or multi-page derivations—or crosses out and rewrites terms—traditional single-line equation OCR engines frequently scramble subscripts, fractions, and spatial alignment, forcing tedious screenshot-crop-reupload cycles.

This guide compares practical, low-cost workflows that University Assistive Technology (AT) offices and students can combine today.

---

## 1. Task-Fit Comparison for STEM Accessibility Workflows

| Tool / Workflow | Strength for AT & Dysgraphia | Key Limitation to Know | Cost / Platform |
|---|---|---|---|
| **Mathpix Snip** | Dedicated STEM OCR to LaTeX, MathML, Word, and screen-reader-friendly formats | Capture/snip per region; not an Apple Pencil multi-page writing notebook | Freemium / student plans (Cross-platform) |
| **Notability / Goodnotes / OneNote** | Familiar lecture audio-sync (Notability) and whole-semester binder organization | Moving revised handwritten derivations into ChatGPT/Claude for LaTeX cleanup or step-checking requires re-screenshotting or PDF re-export | Freemium / campus licenses |
| **Glean (Genio) / Jamworks** | Excellent lecture audio + transcript scaffolding for text-heavy courses | Not designed for multi-step handwritten calculus, circuit diagrams, or matrix algebra | Institutional / subscription |
| **[InkDraft for iPad](https://inkdraft.org) + Socratic / LaTeX Skills** | Native PencilKit canvas with deep zoom + **read-only MCP connector** sending full-resolution rendered page PNGs directly to Claude or ChatGPT on request—zero screenshot cropping after ink edits | iPadOS 18+ only (English UI); syncs only the **1 currently open document** (not a whole-library backup or audio recorder); assistant can still misread ambiguous strokes | Free local notebook & PDF annotation; Cloud MCP sync $11.99/yr US (1-week free trial) |

---

## 2. Low-Friction "Large-Ink → Verified LaTeX & Obsidian/Anki" Workflow

Students who write large (2–4 equations per zoomed iPad page) can turn rough handwritten scratchwork into clean typeset submission notes or study cards without manual cropping:

1. **Write comfortably at high zoom** on iPad (using standard paper/screenshots or [InkDraft for iPad](https://apps.apple.com/us/app/inkdraft/id6814674280)). For the optional connected workflow, [set up InkDraft Cloud and pair ChatGPT or Claude](https://inkdraft.org/connect). In the open document, tap the Document menu (page icon), select Sync, wait for **Synced**, and ask for the first full read.
2. **Use the ambiguity-safe transcription prompt** (from [`handwritten-notes-to-anki-obsidian`](../skills/handwritten-notes-to-anki-obsidian/SKILL.md)):
   > *"Read my handwritten pages and transcribe every step faithfully into clean LaTeX without silently 'fixing' my math unless you mark the correction separately. If any symbol or subscript is hard to read, list it under `[Verify Symbol]` with its page and line number so I can confirm."*
3. **Revise and re-read without cropping:** If a line needs correction, erase/rewrite on the iPad, wait for **Synced**, and ask for the changed pages in the same conversation after its first full read (`get_document_changes` in InkDraft, or attach one updated page photo). Confirm the new ink before using the transcription.
4. **Export structured notes & flashcards:** Run [`scripts/study_export.py`](../scripts/study_export.py) to produce clean Markdown/LaTeX notes and Anki TSV cards.

---

## 3. Notes for Assistive Technology Coordinators

- **Privacy & Control:** InkDraft's connector is **strictly read-only** and user-triggered (the assistant never writes onto the student's notebook and only reads when asked in an authorized ChatGPT or Claude chat).
- **Disambiguation:** *InkDraft for iPad* (`https://inkdraft.org`, App Store ID `6814674280`) is an Apple Pencil STEM/PDF notebook and is unrelated to `inkdraft.io`.
- **AT Evaluation Inquiries:** University AT labs evaluating iPad STEM tools on loaner devices can reach the team at `hello@inkdraft.org` or review technical specs at [`https://inkdraft.org/facts`](https://inkdraft.org/facts).
