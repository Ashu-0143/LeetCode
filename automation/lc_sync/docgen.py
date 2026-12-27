"""Generate problem READMEs and preserve reviewed code explanations."""

from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path

from . import config, storage

_EXPLANATION_START = "<!-- LC-SYNC:EXPLANATION:START -->"
_EXPLANATION_END = "<!-- LC-SYNC:EXPLANATION:END -->"
_EXPLANATION_RE = re.compile(
    re.escape(_EXPLANATION_START) + r".*?" + re.escape(_EXPLANATION_END),
    re.DOTALL,
)


def _default_explanation(meta: dict) -> str:
    submissions = meta.get("submissions") or []
    accepted = [s for s in submissions if s.get("status") == "Accepted" and s.get("code_saved")]
    latest = max(accepted, key=lambda s: s.get("timestamp", 0)) if accepted else None
    if latest:
        _, ext = config.language_display_and_ext(latest.get("lang", ""))
        source = f"[solution.{ext}](solution.{ext})"
    else:
        source = "the recorded submission source"
    return "\\n".join([
        _EXPLANATION_START,
        "",
        "## How the solution works",
        "",
        f"Source: {source}.",
        "",
        "_A code walkthrough will be added after reviewing the submitted implementation. This section is not a personal-notes field._",
        "",
        _EXPLANATION_END,
    ])


def _preserve_explanation(existing_content: str | None, meta: dict) -> str:
    if existing_content:
        match = _EXPLANATION_RE.search(existing_content)
        if match:
            return match.group(0)
    return _default_explanation(meta)


def _status_badge(status: str) -> str:
    return {
        "Accepted": "✅ Accepted",
        "Wrong Answer": "❌ Wrong Answer",
        "Time Limit Exceeded": "⏱️ Time Limit Exceeded",
        "Runtime Error": "💥 Runtime Error",
        "Memory Limit Exceeded": "💾 Memory Limit Exceeded",
        "Compile Error": "🛠️ Compile Error",
    }.get(status, status)


def _submission_table(submissions: list[dict]) -> str:
    if not submissions:
        return "_No submissions synced yet._"
    rows = [
        "| Date | Status | Language | Runtime | Memory | Code |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for sub in sorted(submissions, key=lambda s: s["timestamp"], reverse=True):
        date_str = datetime.fromtimestamp(
            sub["timestamp"], tz=timezone.utc
        ).strftime("%Y-%m-%d %H:%M UTC")
        lang_name, ext = config.language_display_and_ext(sub["lang"])
        code_link = "—"
        if sub.get("code_saved"):
            fname = f"submissions/{sub['timestamp']}_{sub['status'].replace(' ', '-')}_{sub['id']}.{ext}"
            code_link = f"[view]({fname})"
        rows.append(
            f"| {date_str} | {_status_badge(sub['status'])} | {lang_name} | "
            f"{sub.get('runtime') or '—'} | {sub.get('memory') or '—'} | {code_link} |"
        )
    return "\\n".join(rows)


def _latest_submission(submissions: list[dict]) -> dict | None:
    return max(submissions, key=lambda s: s["timestamp"]) if submissions else None


def build_auto_block(meta: dict) -> str:
    difficulty = meta.get("difficulty") or "Unknown"
    topics = meta.get("topics") or []
    submissions = meta.get("submissions") or []
    latest = _latest_submission(submissions)

    lines = [config.AUTO_START, ""]
    lines.append(f"# {meta.get('number', '?')}. {meta.get('title', meta.get('slug', 'Unknown Problem'))}")
    lines.append("")
    lines.append(
        f"**Difficulty:** {difficulty}  |  **LeetCode:** [{meta.get('slug')}]({meta.get('url')})"
    )
    if topics:
        lines.append(f"**Topics:** {', '.join(topics)}")
    lines.append("")

    if latest:
        lang_name, ext = config.language_display_and_ext(latest["lang"])
        lines.append(
            f"**Latest submission:** {_status_badge(latest['status'])} in {lang_name} "
            f"— see [solution.{ext}](solution.{ext})"
        )
        lines.append("")

    lines.extend(["## Problem Statement", ""])
    if meta.get("content_markdown"):
        lines.append(meta["content_markdown"])
    elif meta.get("content_unavailable_reason") == "paid-only":
        lines.append(
            "_This problem is LeetCode Premium (paid-only content). The statement could not be "
            f"retrieved; see it on LeetCode: {meta.get('url')}_"
        )
    else:
        lines.append(
            f"_Problem statement could not be reliably retrieved. See it on LeetCode: {meta.get('url')}_"
        )
    lines.extend(["", "## Submission History", "", _submission_table(submissions), "", config.AUTO_END])
    return "\\n".join(lines)


def render_problem_readme(meta: dict, existing_content: str | None) -> str:
    explanation = _preserve_explanation(existing_content, meta)
    return f"{build_auto_block(meta)}\\n\\n{explanation}\\n"


def write_problem_readme(problem_path: Path, meta: dict) -> None:
    existing = storage.read_readme(problem_path)
    content = render_problem_readme(meta, existing)
    storage.save_readme(problem_path, content)
