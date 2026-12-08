---
name: handwritten-notes-to-anki-obsidian
description: Convert handwritten iPad notes, problem-set corrections, or annotated lecture PDFs into structured Obsidian Markdown (with YAML frontmatter and LaTeX) and Anki-importable TSV flashcards. Supports uploaded images/PDFs or live read-only InkDraft iPad MCP sync.
---

# Handwritten Notes to Anki & Obsidian

Use this skill when a student wants to turn handwritten iPad study notes, worked homework corrections, or annotated lecture slides into permanent **Obsidian** notes and **Anki** spaced-repetition cards.

## Workflow

1. **Ingest the handwritten pages:**
   - If the **InkDraft** MCP connector is available, call `get_full_document` (following `nextCursor` if multi-page) to read the open iPad document's original page images.
   - Otherwise, read the student's uploaded screenshots, photos, or exported PDF.
2. **Extract without hallucinating:**
   - Preserve exact mathematical notation in LaTeX (`$...$` inline, `$$...$$` display for Obsidian; `\(...\)` for Anki MathJax).
   - Flag any illegible or ambiguous handwritten strokes with `[clarify: ...]` instead of guessing.
3. **Structure the output as JSON matching `study_export.py`:**
   ```json
   {
     "title": "Topic Title",
     "course": "MATH 101",
     "date": "2026-12-07",
     "source": "iPad handwritten notes (InkDraft / PDF)",
     "tags": ["calculus", "derivatives"],
     "summary": "2-3 sentence conceptual takeaway.",
     "mistakes_caught": [
       {
         "line": "Line 2",
         "mistake": "Dropped inner derivative factor 2x when applying chain rule.",
         "fix": "Multiply outer derivative by d/dx(x^2) = 2x."
       }
     ],
     "flashcards": [
       {
         "front": "What is \\(\\frac{d}{dx}\\sin(x^2)\\)?",
         "back": "\\(2x\\cos(x^2)\\) by the chain rule.",
         "tags": ["calculus", "chain-rule"]
       }
     ]
   }
   ```
4. **Generate files (when running in a local agent such as Claude Code, Codex, or Antigravity):**
   - Save the JSON and run `python scripts/study_export.py <session.json> --out-dir out/` to produce both the Obsidian `.md` file and the Anki `.tsv` deck.
5. **Card quality rules:**
   - Atomic cards: one concept, formula, or common mistake per card.
   - Always create at least one card for every recurring mistake caught during the session (mistake-driven active recall).
