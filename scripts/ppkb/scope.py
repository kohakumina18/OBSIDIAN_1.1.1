"""Local PPJ knowledge corpus and source boundaries."""

import os
import json
import re
from pathlib import Path

PPJ_FOLDERS = {
    "00_inbox", "02_ba_knowledge", "03_projects", "04_data_dictionary",
    "05_process_library", "06_ai_automation", "07_decision_log", "08_meeting_notes",
    "09_stakeholders", "10_deliverables", "10_reports", "11_project_management", "11_templates",
}
ROOT_DOCUMENT = re.compile(
    r"^(agents\.md$|readme_ppj|ppj[_. -]|wfx[_. -]|gtas[_. -]|ws\d[_. -]|"
    r"mer[_. -]|pur[_. -]|exim[_. -]|acc[_. -]|admin[_. -]|dwh[_. -]|"
    r"det[_. -]|material[_ .-]|leadership_dashboard)", re.I
)
EXCLUDED = re.compile(
    r"(^|[_. -])(archive|backup|raw|transcripts?|recordings?|credentials?|"
    r"passwords?|secrets?|tokens?|private[_ -]?keys?)([_. -]|$)", re.I
)
REDACT = re.compile(
    r"(?im)^(\s*(?:password|passwd|api[_ -]?key|access[_ -]?token|client[_ -]?secret|"
    r"connection[_ -]?string)\s*[:=]).*$"
    r"|[a-z][a-z0-9+.-]*://[^/\s:@]+:[^/\s@]+@"
    r"|\bbearer\s+[a-z0-9_.-]{12,}"
)
PRIVATE_KEY = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", re.S
)


def _excluded(part):
    return (
        part.startswith(".")
        or part.casefold() in {"portfolio_snapshots", "99_attachments", "ppj_kb", "_doi"}
        or EXCLUDED.search(part)
    )


def approved_path(root, path):
    try:
        relative = path.relative_to(root)
    except ValueError:
        return False
    if not relative.parts or not path.resolve().is_relative_to(root):
        return False
    if any(_excluded(part) for part in relative.parts):
        return False
    if len(relative.parts) == 1:
        return bool(ROOT_DOCUMENT.match(relative.name))
    return relative.parts[0].casefold() in PPJ_FOLDERS


def sources(root):
    for directory, folders, files in os.walk(root, followlinks=False):
        parent = Path(directory)
        folders[:] = sorted(
            name for name in folders
            if not _excluded(name)
            and (parent != root or name.casefold() in PPJ_FOLDERS)
            and not (parent / name).is_symlink()
            and (parent / name).resolve().is_relative_to(root)
        )
        for name in sorted(files):
            path = parent / name
            if path.suffix.casefold() in {".md", ".canvas"} and not path.is_symlink():
                if approved_path(root, path):
                    yield path


def strip_credentials(text):
    text = PRIVATE_KEY.sub(
        lambda match: "[private key removed]" + "\n" * match[0].count("\n"), text
    )
    return REDACT.sub(lambda match: (match[1] or "") + " [credential removed]", text)


def sanitized_source(path, text):
    if path.suffix.casefold() != ".canvas":
        return strip_credentials(text)
    canvas = json.loads(text)
    for collection in ("nodes", "edges"):
        for item in canvas.get(collection, []):
            for key in ("text", "label", "file", "url"):
                if isinstance(item.get(key), str):
                    item[key] = strip_credentials(item[key])
    return json.dumps(canvas, ensure_ascii=False)


def source_role(root):
    if root.as_posix() == "/home/nvakhoa/Documents/BA_Obsidian_Vault":
        return "canonical Ubuntu vault"
    if {"usb-vault", "usb_ba_obsidian_vault"} <= {part.casefold() for part in root.parts}:
        return "canonical USB vault"
    return "working copy; canonical vault freshness unverified"
