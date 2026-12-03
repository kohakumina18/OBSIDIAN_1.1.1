"""Token telemetry from Claude Code session transcripts (measured, not estimated).

Claude Code stores each session as JSONL under ~/.claude/projects/<vault-slug>/<session>.jsonl;
assistant messages carry `usage` with input / output / cache-creation / cache-read tokens.
Codex logs are not parsed (format not available here): reported as NOT_AVAILABLE.
"""
from __future__ import annotations

import json
from pathlib import Path


def transcript_dir(vault: Path) -> Path:
    slug = str(vault.resolve()).replace(":", "-").replace("\\", "-").replace("/", "-")
    return Path.home() / ".claude" / "projects" / slug


def _user_text(m: dict) -> str | None:
    c = m.get("message", {}).get("content")
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        for part in c:
            if isinstance(part, dict) and part.get("type") == "text":
                return part.get("text")
    return None


def session_usage(path: Path, split_on: list[str] | None = None) -> dict:
    """Sum usage per segment; a new segment starts at a user message containing a split marker."""
    segs = [{"label": "segment_1", "calls": 0, "input": 0, "output": 0, "cache_creation": 0, "cache_read": 0, "peak_context": 0}]
    seen_ids = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            m = json.loads(line)
        except json.JSONDecodeError:
            continue
        if m.get("type") == "user" and split_on:
            t = _user_text(m) or ""
            mark = next((s for s in split_on if s in t), None)
            if mark and segs[-1]["calls"]:
                segs.append({"label": mark[:40], "calls": 0, "input": 0, "output": 0, "cache_creation": 0, "cache_read": 0, "peak_context": 0})
        if m.get("type") != "assistant":
            continue
        msg = m.get("message", {})
        mid = msg.get("id")
        u = msg.get("usage")
        if not u or mid in seen_ids:   # streamed chunks repeat the same message id/usage
            continue
        seen_ids.add(mid)
        s = segs[-1]
        s["calls"] += 1
        s["input"] += u.get("input_tokens", 0)
        s["output"] += u.get("output_tokens", 0)
        s["cache_creation"] += u.get("cache_creation_input_tokens", 0)
        s["cache_read"] += u.get("cache_read_input_tokens", 0)
        ctx = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)
        s["peak_context"] = max(s["peak_context"], ctx)
    for s in segs:
        s["total_processed"] = s["input"] + s["output"] + s["cache_creation"] + s["cache_read"]
        s["measurement_source"] = f"claude-code transcript {path.name}"
        s["measurement_confidence"] = "MEASURED"
        s["reasoning_tokens"] = "NOT_AVAILABLE"
        s["actual_cost"] = "NOT_AVAILABLE"
    return {"session": path.stem, "segments": segs}
