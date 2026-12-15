#!/usr/bin/env python3
"""Sync catalog.json and regenerate the <!-- CATALOG:START --> ... <!-- CATALOG:END --> block in README.md.

Zero external dependencies (Python 3 standard library only).
"""

from __future__ import annotations

import json
from pathlib import Path
import re
from urllib.parse import quote

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTFLOW_DIR = REPO_ROOT / "ScriptFlow"
CATALOG_PATH = REPO_ROOT / "catalog.json"
README_PATH = REPO_ROOT / "README.md"

START_MARKER = "<!-- CATALOG:START -->"
END_MARKER = "<!-- CATALOG:END -->"

DEFAULT_REPO = "taruma/ScriptBank"
DEFAULT_BRANCH = "main"
DEFAULT_SCRIPTFLOW_APP = "https://scriptflow.taruma.my.id"

TIMESTAMP_SUFFIX_RE = re.compile(r"-\d{8}-\d{6}-[0-9a-fA-F]{6,12}$")


def derive_title_from_path(rel_path: str) -> str:
    """Derives a readable Title Case label from a ScriptFlow filename."""
    stem = Path(rel_path).stem
    stem = TIMESTAMP_SUFFIX_RE.sub("", stem)
    words = [w for w in stem.replace("_", "-").split("-") if w]
    return " ".join(w.capitalize() for w in words) or stem


def build_raw_github_url(github_repo: str, branch: str, rel_path: str) -> str:
    """Builds the CORS-enabled raw.githubusercontent.com URL for a file."""
    clean_rel = rel_path.lstrip("/")
    return f"https://raw.githubusercontent.com/{github_repo}/{branch}/{clean_rel}"


def build_scriptflow_launch_url(scriptflow_app: str, raw_url: str) -> str:
    """Builds a ?url= launch link for ScriptFlow."""
    base = scriptflow_app.rstrip("/")
    return f"{base}/?url={quote(raw_url, safe='')}"


def load_catalog() -> dict:
    """Loads catalog.json or initializes a clean default structure."""
    if CATALOG_PATH.is_file():
        data = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            data.setdefault("github_repo", DEFAULT_REPO)
            data.setdefault("branch", DEFAULT_BRANCH)
            data.setdefault("scriptflow_app", DEFAULT_SCRIPTFLOW_APP)
            data.setdefault("scripts", {})
            data.setdefault("agent_packs", {})
            return data
    return {
        "github_repo": DEFAULT_REPO,
        "branch": DEFAULT_BRANCH,
        "scriptflow_app": DEFAULT_SCRIPTFLOW_APP,
        "scripts": {},
        "agent_packs": {},
    }


def classify_json(path: Path) -> str | None:
    """Classifies a ScriptFlow JSON file as 'script', 'agent_pack', or None."""
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(payload, dict):
        return None
    if isinstance(payload.get("document"), dict):
        return "script"
    if payload.get("format") == "auteur-agent-context-pack":
        return "agent_pack"
    return None


def sync_catalog(catalog: dict) -> tuple[dict, list[str], list[str]]:
    """Discovers ScriptFlow/*.json files while preserving user-defined titles & clip_url values."""
    existing_scripts: dict = catalog.get("scripts") or {}
    existing_packs: dict = catalog.get("agent_packs") or {}

    discovered_scripts: list[str] = []
    discovered_packs: list[str] = []

    if SCRIPTFLOW_DIR.is_dir():
        for json_file in sorted(SCRIPTFLOW_DIR.rglob("*.json")):
            rel_path = json_file.relative_to(REPO_ROOT).as_posix()
            kind = classify_json(json_file)
            if kind == "script":
                discovered_scripts.append(rel_path)
            elif kind == "agent_pack":
                discovered_packs.append(rel_path)

    next_scripts: dict[str, dict[str, str]] = {}
    for rel_path in discovered_scripts:
        prev = existing_scripts.get(rel_path) if isinstance(existing_scripts.get(rel_path), dict) else {}
        title = str(prev.get("title") or "").strip() or derive_title_from_path(rel_path)
        clip_url = str(prev.get("clip_url") or "").strip()
        next_scripts[rel_path] = {
            "title": title,
            "clip_url": clip_url,
        }

    next_packs: dict[str, dict[str, str]] = {}
    for rel_path in discovered_packs:
        prev = existing_packs.get(rel_path) if isinstance(existing_packs.get(rel_path), dict) else {}
        title = str(prev.get("title") or "").strip() or derive_title_from_path(rel_path)
        next_packs[rel_path] = {"title": title}

    updated = {
        "github_repo": catalog.get("github_repo") or DEFAULT_REPO,
        "branch": catalog.get("branch") or DEFAULT_BRANCH,
        "scriptflow_app": catalog.get("scriptflow_app") or DEFAULT_SCRIPTFLOW_APP,
        "scripts": next_scripts,
        "agent_packs": next_packs,
    }
    return updated, discovered_scripts, discovered_packs


def render_script_table(entries: list[tuple[str, dict[str, str]]], catalog: dict) -> list[str]:
    """Renders a 3-column Markdown table: Title | Clip | ScriptFlow."""
    github_repo = catalog["github_repo"]
    branch = catalog["branch"]
    app_url = catalog["scriptflow_app"]

    lines = [
        "| Title | Clip | ScriptFlow |",
        "| :--- | :--- | :--- |",
    ]
    for rel_path, meta in entries:
        title = meta["title"].replace("|", "\\|")
        clip_url = meta.get("clip_url", "").strip()
        raw_url = build_raw_github_url(github_repo, branch, rel_path)
        sf_url = build_scriptflow_launch_url(app_url, raw_url)

        title_cell = f"[{title}]({rel_path})"
        clip_cell = f"[Watch Clip]({clip_url})" if clip_url else "—"
        sf_cell = f"[Open in ScriptFlow]({sf_url})"
        lines.append(f"| {title_cell} | {clip_cell} | {sf_cell} |")
    return lines


def render_catalog_markdown(catalog: dict) -> str:
    """Builds the Markdown block placed between CATALOG markers in README.md."""
    scripts: dict[str, dict[str, str]] = catalog.get("scripts", {})
    packs: dict[str, dict[str, str]] = catalog.get("agent_packs", {})

    extras_entries = sorted(
        ((path, meta) for path, meta in scripts.items() if path.startswith("ScriptFlow/vector-film-extras/")),
        key=lambda item: item[1]["title"].lower(),
    )
    standalone_entries = sorted(
        ((path, meta) for path, meta in scripts.items() if not path.startswith("ScriptFlow/vector-film-extras/")),
        key=lambda item: item[1]["title"].lower(),
    )

    sections: list[str] = []

    if extras_entries:
        sections.append(f"### Vector Film — Extras (`{len(extras_entries)}`)\n")
        sections.extend(render_script_table(extras_entries, catalog))
        sections.append("")

    if standalone_entries:
        sections.append(f"### Standalone Scripts (`{len(standalone_entries)}`)\n")
        sections.extend(render_script_table(standalone_entries, catalog))
        sections.append("")

    if packs:
        sections.append(f"### Agent Packs (`{len(packs)}`)\n")
        sections.append("| Pack | File |")
        sections.append("| :--- | :--- |")
        for rel_path, meta in sorted(packs.items(), key=lambda item: item[1]["title"].lower()):
            title = meta["title"].replace("|", "\\|")
            sections.append(f"| {title} | [{Path(rel_path).name}]({rel_path}) |")
        sections.append("")

    return "\n".join(sections).rstrip()


def update_readme_catalog(catalog_md: str) -> None:
    """Replaces only the section between CATALOG:START and CATALOG:END in README.md."""
    if not README_PATH.is_file():
        raise FileNotFoundError(f"Missing README.md at {README_PATH}")

    content = README_PATH.read_text(encoding="utf-8")
    if START_MARKER not in content or END_MARKER not in content:
        raise ValueError(f"README.md must contain both {START_MARKER!r} and {END_MARKER!r} markers")

    before, rest = content.split(START_MARKER, 1)
    _, after = rest.split(END_MARKER, 1)

    new_content = f"{before}{START_MARKER}\n{catalog_md}\n{END_MARKER}{after}"
    README_PATH.write_text(new_content, encoding="utf-8")


def main() -> None:
    catalog = load_catalog()
    updated_catalog, scripts, packs = sync_catalog(catalog)
    CATALOG_PATH.write_text(json.dumps(updated_catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    catalog_md = render_catalog_markdown(updated_catalog)
    update_readme_catalog(catalog_md)
    print(f"Updated catalog.json and README.md ({len(scripts)} scripts, {len(packs)} agent packs).")


if __name__ == "__main__":
    main()
