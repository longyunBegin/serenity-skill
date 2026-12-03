#!/usr/bin/env python3
"""Lightweight Agent Skill validator for this repository."""
from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

# Copied by every host install. READMEs and scripts stay out of this list.
RUNTIME_FILES = (
    "LICENSE",
    "agents/openai.yaml",
    "references/bottleneck-valuation.md",
    "references/deep-research-workflow.md",
    "references/evidence-ladder.md",
    "references/market-source-playbook.md",
    "references/output-style-and-language.md",
    "references/public-profile-and-evaluation.md",
    "references/research-sources.md",
    "references/risk-and-compliance.md",
    "references/serenity-dialogue-protocol.md",
    "assets/research-prompt-pack.md",
    "assets/thesis-template.md",
    "examples/a-share-ai-semiconductor-demo.md",
    "examples/cpo-company-challenge.md",
    "examples/demo-conversation.md",
)

# Verbatim markers. A sentence split across lines does not match.
X_ROUTE_MARKERS = (
    "custom.x_thread",
    "x_post_fetch",
    "get_posts_by_id",
    "search_posts_all",
    "get_users_by_username",
    "get_users_posts",
    "trackserenity.com",
    "Do not use a browser or the Grok Build CLI (`grok`) for a public post.",
)

MUST_CONTAIN = {
    "SKILL.md": X_ROUTE_MARKERS
    + (
        "**Muse:**",
        "**Grok Bot:**",
        "WebSearch",
        "WebFetch",
        "Prioritize US and European markets",
    ),
    "references/evidence-ladder.md": X_ROUTE_MARKERS,
    "references/public-profile-and-evaluation.md": X_ROUTE_MARKERS,
    "README.md": X_ROUTE_MARKERS[:6]
    + (
        "### Codex",
        "### Claude Code",
        "### Muse",
        "### Grok Bot",
        "https://github.com/longyunBegin/serenity-skill",
        "https://docs.grok.com/grok-bot/skills-routines-and-automations",
        "WebSearch",
        "WebFetch",
        "trackserenity.com",
        "SERENITY_DIR:?",
        'set -euo pipefail',
        '[ "${dest##*/}" != "serenity-skill" ]',
        "不要收录 README",
        "不要用浏览器，也不要使用 Grok Build CLI（`grok`）读取公开帖。",
    ),
    "README.en.md": X_ROUTE_MARKERS
    + (
        "### Codex",
        "### Claude Code",
        "### Muse",
        "### Grok Bot",
        "https://github.com/longyunBegin/serenity-skill",
        "https://docs.grok.com/grok-bot/skills-routines-and-automations",
        "WebSearch",
        "WebFetch",
        "SERENITY_DIR:?",
        "set -euo pipefail",
        '[ "${dest##*/}" != "serenity-skill" ]',
        "Do not include README",
    ),
    "agents/openai.yaml": (
        "display_name:",
        "allow_implicit_invocation:",
    ),
    "CHANGELOG.md": (
        "## 1.3.0",
        "get_posts_by_id",
        "WebSearch",
    ),
}


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter closing delimiter missing")
    front = text[4:end].strip().splitlines()
    data: dict[str, str] = {}
    for line in front:
        if not line.strip() or line.startswith(" "):
            continue
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"')
    return data


def require_file(root: Path, relative: str, errors: list[str], seen_missing: set[str]) -> str | None:
    path = root / relative
    if path.is_file():
        return path.read_text(encoding="utf-8")
    if relative not in seen_missing:
        seen_missing.add(relative)
        errors.append(f"missing required file: {relative}")
    return None


def require_markers(relative: str, text: str, markers: tuple[str, ...], errors: list[str]) -> None:
    for marker in markers:
        if marker not in text:
            errors.append(f"{relative}: missing required marker {marker!r}")


def main() -> None:
    root = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()).resolve()
    errors: list[str] = []
    seen_missing: set[str] = set()
    skill_text = require_file(root, "SKILL.md", errors, seen_missing)
    if skill_text is None:
        for error in errors:
            print(f"ERROR: {error}")
        raise SystemExit(1)

    try:
        data = parse_frontmatter(skill_text)
    except ValueError as exc:
        errors.append(str(exc))
        data = {}

    name = data.get("name", "")
    description = data.get("description", "")
    if not name:
        errors.append("name is required")
    elif not NAME_RE.match(name):
        errors.append("name must be lowercase letters/numbers/hyphens and cannot start/end with hyphen")
    elif len(name) > 64:
        errors.append("name exceeds 64 characters")
    elif root.name != name:
        errors.append(f"parent directory name '{root.name}' must match name '{name}'")
    if not description:
        errors.append("description is required")
    elif len(description) > 1024:
        errors.append(f"description exceeds 1024 characters: {len(description)}")

    for relative in RUNTIME_FILES:
        require_file(root, relative, errors, seen_missing)

    for relative, markers in MUST_CONTAIN.items():
        text = skill_text if relative == "SKILL.md" else require_file(root, relative, errors, seen_missing)
        if text is None:
            continue
        require_markers(relative, text, markers, errors)

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        raise SystemExit(1)
    print(
        f"OK: {name} ({len(description)} description chars); "
        "runtime package and host routes checked"
    )


if __name__ == "__main__":
    main()
