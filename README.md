# Student AI Study Loop

**Open-source skills, prompt workflows, and Anki/Obsidian export utilities for students integrating ChatGPT, Claude, Claude Code, Codex, and Gemini into handwritten iPad & PDF study sessions.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Students who study STEM, medicine, law, or humanities on an iPad with Apple Pencil hit the same friction loop when using AI:
1. Solve a problem or annotate a lecture PDF by hand.
2. Export or screenshot it into ChatGPT or Claude.
3. Get a hint, fix one line in your handwriting, and **have to screenshot and re-upload all over again**—or let the AI spoil the whole answer.

**Student AI Study Loop** solves both halves of that problem:
- **Pedagogy (Agent Skills):** Hint-first Socratic tutoring and spaced-repetition extraction skills (`skills/`) that work in **Claude Code, Claude Desktop, Cursor, Codex CLI, Gemini CLI, and ChatGPT**.
- **Export Utility (Zero-dependency Python CLI):** Convert structured AI study-session outputs into **Obsidian Markdown** (with YAML frontmatter + LaTeX) and **Anki-ready TSV flashcards** (`scripts/study_export.py`).
- **Input-Agnostic iPad Workflows:** Works with ordinary **screenshots/PDFs** (Goodnotes, Notability, Apple Notes) *or* **zero-screenshot live sync** via [InkDraft for iPad](https://inkdraft.org) (a native iPadOS Apple Pencil notebook with a read-only MCP connector for supported ChatGPT and Claude sessions; local notebook use is free, and connected reads require InkDraft Cloud).

---

## Included Agent Skills

| Skill | Path | What it does |
|---|---|---|
| **Socratic Handwriting Tutor** | [`skills/socratic-handwriting-tutor/SKILL.md`](skills/socratic-handwriting-tutor/SKILL.md) | Finds the **first** unsupported or incorrect line in handwritten math/physics/chemistry/engineering work without spoiling the rest of the solution; asks for clarification on ambiguous notation; verifies the student's revised handwriting on re-read. |
| **Handwritten Notes → Anki & Obsidian** | [`skills/handwritten-notes-to-anki-obsidian/SKILL.md`](skills/handwritten-notes-to-anki-obsidian/SKILL.md) | Extracts clean LaTeX, structured Obsidian study notes, and high-yield Anki flashcards from handwritten iPad pages or annotated lecture PDFs. |

### Quick Install (Claude / Claude Code / Cursor / Codex / Antigravity)

**Try the standalone tutor with a screenshot or PDF.** You don’t need InkDraft, an iPad, or an InkDraft Cloud subscription for this path.

In Claude Code, run these commands in a shell to make a fresh copy and install the tutor in that project:

```bash
git clone https://github.com/BradleyBrewington/student-ai-study-loop.git
cd student-ai-study-loop
mkdir -p .claude/skills
cp -R skills/socratic-handwriting-tutor .claude/skills/
claude
```

In Claude Code, attach a screenshot or PDF of a non-sensitive practice problem and invoke `/socratic-handwriting-tutor`. Ask: “Which line has the first mistake? Give me one hint, not the answer.” After you fix it, attach a fresh copy and ask the tutor to check the revised line. For another Agent Skills client, use its own project skill folder and verify that it can read the image or PDF before using it.

**Optional: live iPad reads and rereads.** The separate [InkDraft Claude marketplace plugin](https://github.com/BradleyBrewington/inkdraft-claude-plugin) includes its own handwriting and diagram skills, not the standalone tutor above. [Install InkDraft on iPad](https://apps.apple.com/us/app/inkdraft/id6814674280), then [set up InkDraft Cloud and pair Claude](https://inkdraft.org/connect) with the same InkDraft account. To add the optional bundle in Claude Code, use:

```text
/plugin install inkdraft --marketplace BradleyBrewington/inkdraft-claude-plugin
```

For Claude and Claude Desktop, the marketplace steps are in the [InkDraft plugin README](https://github.com/BradleyBrewington/inkdraft-claude-plugin#quick-install). The connector can also be added separately from [Claude’s directory](https://claude.ai/directory/inkdraft).

---

## Choosing Your iPad → AI Input Layer

All skills in this repo work with whichever iPad note-taking setup you already use:

| Workflow | Best For | Iterative Edit Loop (Fix 1 Line → Recheck) | Setup |
|---|---|---|---|
| **Screenshots / Share Sheet** (Apple Notes, Goodnotes, Notability) | Occasional one-off questions | Manual screenshot + re-upload each revision | Built-in, free |
| **PDF Export** (Goodnotes, Notability, LiquidText) | End-of-week summaries & NotebookLM | Manual re-export per change | Built-in |
| **Built-in App AI** (Goodnotes AI, Notability Learn, Apple Math Notes) | Quick in-app hints without switching apps | Stays inside the notebook app (not ChatGPT/Claude) | App subscription / iPadOS |
| **[InkDraft for iPad](https://inkdraft.org)** (Read-only MCP) | Repeated STEM problem-solving & annotated PDFs in a supported ChatGPT or Claude conversation | Finish a full read in the same chat, edit with Apple Pencil, wait for *Synced*, then ask for the changed pages without taking another screenshot | [App Store](https://apps.apple.com/us/app/inkdraft/id6814674280) + [Connect Guide](https://inkdraft.org/connect) (local notebook free; Cloud $11.99/yr in the US) |

> **Note on disambiguation:** *InkDraft for iPad* (`inkdraft.org`, iPadOS handwriting notebook + read-only MCP) is unrelated to `inkdraft.io` (client proposal/contract software).

---

## Export CLI: Study Session JSON → Obsidian + Anki

After your AI assistant extracts key concepts and Q&A from your handwritten notes (using the `handwritten-notes-to-anki-obsidian` skill), export them directly to your Obsidian vault and Anki deck:

```bash
python scripts/study_export.py examples/calculus-session.json --out-dir out/
```

This generates:
- `out/<slug>.md` — Obsidian note with YAML frontmatter, tags, source metadata, LaTeX math, and mistake-log callouts.
- `out/<slug>-anki.tsv` — Tab-separated Anki import file (`Front`, `Back`, `Tags`) with MathJax-safe `\( ... \)` notation.

Run the test suite:
```bash
python -m unittest discover -s tests -v
```

---

## Specialized Workflow Guides (Exam Prep, Tutoring Centers & Accessibility)

- **[FE/PE, Actuarial (Exam P/FM) & MCAT Self-Study Protocol](docs/professional-exams-fe-actuarial-mcat.md)** — anti-spoiler formula-handbook checking + personal Anki error-log export (`examples/exam-prep-session.json`)
- **[5-Minute Pre-Tutor Queue Triage for University Math & STEM Learning Centers](docs/tutoring-center-queue-triage.md)** — academic-integrity-safe first-error triage while students wait in drop-in peer-tutoring queues
- **[Assistive Technology Guide: Dysgraphia & Motor Accommodations in STEM](docs/assistive-technology-dysgraphia-stem.md)** — large-ink iPad handwriting to ambiguity-checked LaTeX, Obsidian, and Anki without manual screenshot cropping
- **[Interactive Two-Read Freshness Challenge (Client-Side Self-Check)](https://bradleybrewington.github.io/inkdraft-mcp-docs/two-read-challenge/)** — 5-minute browser self-test comparing manual screenshot re-uploads vs. live synced page re-reads on your own iPad

---

## Localized Student Workflow Guides

- [日本語 (Japanese): iPadの手書きノートとChatGPT・Claudeを連携する学習ワークフロー](docs/i18n/ja.md)
- [Español (Spanish): Flujo de estudio con iPad, Apple Pencil y ChatGPT/Claude](docs/i18n/es.md)
- [Deutsch (German): iPad-Handschrift & KI-Lernworkflow mit ChatGPT und Claude](docs/i18n/de.md)
- [한국어 (Korean): 아이패드 필기 노트와 ChatGPT·Claude 연동 학습 워크플로우](docs/i18n/ko.md)

---

## Related Open Resources

- **Handwritten STEM Evaluation & Reproducibility Pack:** [handwritten-stem-study-benchmark](https://github.com/BradleyBrewington/handwritten-stem-study-benchmark) (open synthetic calculus & two-read fixtures, deterministic generator, and scorer)
- **InkDraft MCP Technical Reference:** [inkdraft-mcp-docs](https://github.com/BradleyBrewington/inkdraft-mcp-docs)

## License

MIT License — see [LICENSE](LICENSE).
