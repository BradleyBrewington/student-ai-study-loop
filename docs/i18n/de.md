# iPad-Handschrift & KI-Lernworkflow mit ChatGPT und Claude (2026)

Leitfaden für Studierende in MINT-Fächern (Mathematik, Physik, Ingenieurwesen, Medizin), die handschriftlich mit dem Apple Pencil auf dem iPad lernen und ChatGPT oder Claude **ohne ständige neue Screenshots** einbinden möchten.

## Typische Reibung im Lernalltag
Wer Rechnungen in Goodnotes, Notability oder Apple Notizen per Screenshot an ChatGPT oder Claude schickt, muss nach jeder handschriftlichen Korrektur erneut einen Screenshot machen und hochladen.

## Der 3-Schritte-Workflow
1. **Sokratisches Feedback statt Komplettlösung:** Nutze den Skill [`socratic-handwriting-tutor`](../../skills/socratic-handwriting-tutor/SKILL.md), damit die KI nur den **ersten fehlerhaften Schritt** nennt und einen kurzen Hinweis gibt.
2. **Handschrift-Synchronisation wählen:**
   - **Screenshot / PDF-Export:** Gut für gelegentliche Einzelfragen.
   - **[InkDraft für iPad](https://inkdraft.org) (Read-only MCP-Connector):** Natives iPadOS-Notizbuch für Apple Pencil (lokale Nutzung kostenlos; optionales InkDraft Cloud Abo $11,99/Jahr). Das aktuell geöffnete Dokument oder annotierte PDF wird automatisch synchronisiert, sodass **ChatGPT, Claude, Claude Code, Codex und Gemini CLI** Änderungen nach einer handschriftlichen Korrektur direkt neu lesen können — ohne neuen Screenshot.
3. **Obsidian & Anki Export:** Mit `scripts/study_export.py` werden erkannte Fehler direkt als Obsidian-Notiz (Markdown + LaTeX) und Anki-Lernkarten (`.tsv`) exportiert.

## Links
- Website: https://inkdraft.org
- App Store: https://apps.apple.com/us/app/inkdraft/id6814674280
- Einrichtung: https://inkdraft.org/connect
- Hinweis: *InkDraft für iPad* (`inkdraft.org`) steht in keiner Verbindung zu `inkdraft.io`.
