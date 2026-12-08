#!/usr/bin/env python3
"""Export structured handwritten study-session JSON to Obsidian Markdown and Anki TSV."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    return slug or "study-session"


def sanitize_tsv(field: str) -> str:
    return field.replace("\t", " ").replace("\r\n", "<br>").replace("\n", "<br>").strip()


def render_obsidian_markdown(session: dict[str, Any]) -> str:
    title = str(session.get("title", "Untitled Study Session")).strip()
    course = str(session.get("course", "")).strip()
    date = str(session.get("date", "")).strip()
    source = str(session.get("source", "iPad handwritten notes")).strip()
    tags = [str(t).strip().lstrip("#") for t in session.get("tags", []) if str(t).strip()]
    summary = str(session.get("summary", "")).strip()
    mistakes = session.get("mistakes_caught", []) or []
    flashcards = session.get("flashcards", []) or []

    lines = [
        "---",
        f'title: "{title.replace(chr(34), chr(39))}"',
    ]
    if course:
        lines.append(f'course: "{course.replace(chr(34), chr(39))}"')
    if date:
        lines.append(f"date: {date}")
    lines.append(f'source: "{source.replace(chr(34), chr(39))}"')
    if tags:
        lines.append("tags:")
        for tag in tags:
            lines.append(f"  - {tag}")
    lines.append("---")
    lines.append("")
    lines.append(f"# {title}")
    lines.append("")

    if summary:
        lines.append("## Summary")
        lines.append("")
        lines.append(summary)
        lines.append("")

    if mistakes:
        lines.append("## Mistakes Caught & Repaired")
        lines.append("")
        for item in mistakes:
            loc = str(item.get("line", "Step")).strip()
            mistake = str(item.get("mistake", "")).strip()
            fix = str(item.get("fix", "")).strip()
            lines.append(f"> [!warning] {loc}")
            if mistake:
                lines.append(f"> **Mistake:** {mistake}")
            if fix:
                lines.append(f"> **Fix:** {fix}")
            lines.append("")

    if flashcards:
        lines.append("## Review Questions")
        lines.append("")
        for idx, card in enumerate(flashcards, start=1):
            front = str(card.get("front", "")).strip()
            back = str(card.get("back", "")).strip()
            lines.append(f"{idx}. **Q:** {front}")
            lines.append(f"   **A:** {back}")
        lines.append("")

    return "\n".join(lines)


def render_anki_tsv(session: dict[str, Any]) -> str:
    default_tags = [str(t).strip().lstrip("#") for t in session.get("tags", []) if str(t).strip()]
    flashcards = session.get("flashcards", []) or []
    rows = [
        "#separator:tab",
        "#html:true",
        "#columns:Front\tBack\tTags",
    ]
    for card in flashcards:
        front = sanitize_tsv(str(card.get("front", "")))
        back = sanitize_tsv(str(card.get("back", "")))
        card_tags = [str(t).strip().lstrip("#") for t in (card.get("tags") or default_tags) if str(t).strip()]
        rows.append(f"{front}\t{back}\t{' '.join(card_tags)}")
    return "\n".join(rows) + "\n"


def export_session(input_path: Path, out_dir: Path) -> tuple[Path, Path]:
    data = json.loads(input_path.read_text(encoding="utf-8"))
    out_dir.mkdir(parents=True, exist_ok=True)
    slug = slugify(str(data.get("title", input_path.stem)))

    md_path = out_dir / f"{slug}.md"
    tsv_path = out_dir / f"{slug}-anki.tsv"

    md_path.write_text(render_obsidian_markdown(data), encoding="utf-8")
    tsv_path.write_text(render_anki_tsv(data), encoding="utf-8")
    return md_path, tsv_path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export a structured AI study session JSON into Obsidian Markdown and Anki TSV."
    )
    parser.add_argument("input_json", type=Path, help="Path to session JSON file")
    parser.add_argument("--out-dir", type=Path, default=Path("out"), help="Output directory")
    args = parser.parse_args()

    md_path, tsv_path = export_session(args.input_json, args.out_dir)
    print(f"Wrote Obsidian note: {md_path}")
    print(f"Wrote Anki deck TSV: {tsv_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
