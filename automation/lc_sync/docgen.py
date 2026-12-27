"""Generate problem READMEs while preserving owner-written notes."""
from __future__ import annotations
import re
from pathlib import Path
from . import config, storage

_PERSONAL_RE = re.compile(re.escape(config.PERSONAL_START) + r".*?" + re.escape(config.PERSONAL_END), re.DOTALL)
_OLD_EMPTY_MARKERS = (
    "_How I personally solved it — write this yourself._",
    "_Mistakes made, edge cases missed, anything worth remembering._",
    "_Anything useful for next time._",
)

def _reference_block(meta: dict) -> str:
    submissions = meta.get("submissions") or []
    accepted = [s for s in submissions if s.get("status") == "Accepted" and s.get("code_saved")]
    latest = max(accepted, key=lambda s: s.get("timestamp", 0)) if accepted else None
    topics = meta.get("topics") or []
    lines = [config.PERSONAL_START, "", "## Solution reference", "",
        "This section is generated from recorded submissions. It describes the files and concepts available in this repository without guessing at the author's personal reasoning.", ""]
    if latest:
        lang_name, ext = config.language_display_and_ext(latest.get("lang", ""))
        lines += [f"- **Accepted language:** {lang_name}", f"- **Solution file:** [solution.{ext}](solution.{ext})"]
    else:
        lines.append("- **Solution file:** No accepted source file is currently recorded.")
    if topics:
        lines.append(f"- **LeetCode topics:** {', '.join(topics)}")
    lines += ["", "### Review notes", "",
        "- Check the constraints and edge cases in the problem statement.",
        "- Read the linked implementation to see how the recorded solution handles the problem.",
        "- Work out time and space complexity from the actual implementation before treating it as an optimized approach.",
        "", config.PERSONAL_END]
    return "\n".join(lines)

def _extract_existing_personal_block(existing_content: str | None, meta: dict) -> str:
    if not existing_content:
        return _reference_block(meta)
    match = _PERSONAL_RE.search(existing_content)
    if match:
        block = match.group(0)
        if any(marker in block for marker in _OLD_EMPTY_MARKERS):
            return _reference_block(meta)
        return block
    auto_end_idx = existing_content.find(config.AUTO_END)
    if auto_end_idx != -1:
        trailing = existing_content[auto_end_idx + len(config.AUTO_END):].strip()
        if trailing:
            return f"{config.PERSONAL_START}\n\n{trailing}\n\n{config.PERSONAL_END}\n"
    return _reference_block(meta)

def _status_badge(status: str) -> str:
    return {"Accepted":"✅ Accepted","Wrong Answer":"❌ Wrong Answer","Time Limit Exceeded":"⏱️ Time Limit Exceeded","Runtime Error":"💥 Runtime Error","Memory Limit Exceeded":"💾 Memory Limit Exceeded","Compile Error":"🛠️ Compile Error"}.get(status, status)

def _submission_table(submissions: list[dict]) -> str:
    if not submissions:
        return "_No submissions synced yet._"
    rows = ["| Date | Status | Language | Runtime | Memory | Code |","| --- | --- | --- | --- | --- | --- |"]
    for sub in sorted(submissions, key=lambda s:s["timestamp"], reverse=True):
        from datetime import datetime, timezone
        date_str = datetime.fromtimestamp(sub["timestamp"], tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        lang_name, ext = config.language_display_and_ext(sub["lang"])
        code_link = "—"
        if sub.get("code_saved"):
            fname = f"submissions/{sub['timestamp']}_{sub['status'].replace(' ', '-')}_{sub['id']}.{ext}"
            code_link = f"[view]({fname})"
        rows.append(f"| {date_str} | {_status_badge(sub['status'])} | {lang_name} | {sub.get('runtime') or '—'} | {sub.get('memory') or '—'} | {code_link} |")
    return "\n".join(rows)

def _latest_submission(submissions: list[dict]) -> dict | None:
    return max(submissions, key=lambda s:s["timestamp"]) if submissions else None

def build_auto_block(meta: dict) -> str:
    difficulty = meta.get("difficulty") or "Unknown"
    topics = meta.get("topics") or []
    submissions = meta.get("submissions") or []
    latest = _latest_submission(submissions)
    lines = [config.AUTO_START, "", f"# {meta.get('number', '?')}. {meta.get('title', meta.get('slug', 'Unknown Problem'))}", "",
        f"**Difficulty:** {difficulty}  |  **LeetCode:** [{meta.get('slug')}]({meta.get('url')})"]
    if topics:
        lines.append(f"**Topics:** {', '.join(topics)}")
    lines.append("")
    if latest:
        lang_name, ext = config.language_display_and_ext(latest["lang"])
        lines += [f"**Latest submission:** {_status_badge(latest['status'])} in {lang_name} — see [solution.{ext}](solution.{ext})", ""]
    lines += ["## Problem Statement", ""]
    if meta.get("content_markdown"):
        lines.append(meta["content_markdown"])
    elif meta.get("content_unavailable_reason") == "paid-only":
        lines.append(f"_This problem is LeetCode Premium (paid-only content). The statement could not be retrieved; see it on LeetCode: {meta.get('url')}_")
    else:
        lines.append(f"_Problem statement could not be reliably retrieved. See it on LeetCode: {meta.get('url')}_")
    lines += ["", "## Submission History", "", _submission_table(submissions), "", config.AUTO_END]
    return "\n".join(lines)

def render_problem_readme(meta: dict, existing_content: str | None) -> str:
    return f"{build_auto_block(meta)}\n\n{_extract_existing_personal_block(existing_content, meta)}\n"

def write_problem_readme(problem_path: Path, meta: dict) -> None:
    existing = storage.read_readme(problem_path)
    storage.save_readme(problem_path, render_problem_readme(meta, existing))
