# Socratic Handwriting Tutor

Get one useful hint for the first mistake in handwritten STEM work, then check your revised work without being given the full solution.

## Start with a screenshot or PDF (no InkDraft account required)

Use the [skill instructions](SKILL.md) with a compatible assistant that can inspect uploaded images or PDF pages. In Claude Code, this session-only setup loads the skill without installing a marketplace globally:

```sh
git clone https://github.com/BradleyBrewington/student-ai-study-loop.git
cd student-ai-study-loop
claude --plugin-dir ./skills/socratic-handwriting-tutor
```

Attach a non-sensitive practice problem and ask: “Which line has the first mistake? Give me one hint, not the answer.” Fix the line, attach a fresh image or PDF, and ask for a recheck. In Claude Code the loaded skill can be called as `/socratic-handwriting-tutor:socratic-handwriting-tutor`. Other clients have their own skill-loading and image-upload steps; see the [project guide](../../README.md). [Claude Code's session-only plugin documentation](https://code.claude.com/docs/en/plugins/install#jetbrains-non-interactive-runs-and-the-agent-sdk) explains this testing route.

## Optional: reread the actual open iPad notebook

If repeatedly exporting screenshots is the problem, [download InkDraft for iPad from the App Store](https://apps.apple.com/us/app/inkdraft/id6814674280).

1. Before subscribing, check that InkDraft is available in your App Store territory and that your chosen assistant supports the InkDraft connection. [Setup and compatibility](https://inkdraft.org/connect).
2. Open InkDraft on iPad and write or import a practice page. Local notebook use is free; connected reads need an eligible InkDraft Cloud plan and separately eligible assistant access.
3. Follow the setup guide to connect the same InkDraft account and sign-in method in ChatGPT or Claude. Open the intended document and wait for **Synced**.
4. Ask the assistant to read the entire current document. After a revision, wait for **Synced** again and ask for a fresh check in the same conversation. [Tool and pagination reference](https://inkdraft.org/mcp-reference).

The connector is optional for the tutor. It reads the current synced document, not the entire iPad or every notebook. No export is needed for that supported connected workflow, but the assistant must actually fetch the new images after a revision.

The tutor is maintained by InkDraft's maker. It is available for independent screenshot/PDF use as well as the optional connected workflow.
