#!/usr/bin/env python3
"""Validate SKILL.md frontmatter, internal Markdown links, and README layout."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)


def github_slug(heading: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", heading)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"\s+", "-", text)
    return text


def collect_anchors(md_text: str) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for match in HEADING_RE.finditer(md_text):
        slug = github_slug(match.group(2))
        if slug in counts:
            counts[slug] += 1
            anchors.add(f"{slug}-{counts[slug]}")
        else:
            counts[slug] = 0
            anchors.add(slug)
    return anchors


def check_frontmatter(skill_path: Path) -> list[str]:
    errors: list[str] = []
    text = skill_path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return ["SKILL.md must begin with YAML frontmatter (---)."]
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        return ["SKILL.md YAML frontmatter is not closed with ---."]
    fm = parts[1]
    if not re.search(r"^name:\s*manuscript-writing\s*$", fm, re.MULTILINE):
        errors.append("SKILL.md frontmatter must declare 'name: manuscript-writing'.")
    if not re.search(r"^description:\s*\S+", fm, re.MULTILINE):
        errors.append("SKILL.md frontmatter must include a non-empty 'description'.")
    line_count = len(text.splitlines())
    if line_count > 140:
        errors.append(f"SKILL.md is {line_count} lines; keep it concise (<= 140 lines).")
    return errors


def check_markdown_links(root: Path) -> list[str]:
    errors: list[str] = []
    md_files = [
        p
        for p in root.rglob("*.md")
        if ".git" not in p.parts
    ]
    anchor_cache: dict[Path, set[str]] = {}

    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        # Strip fenced code blocks before scanning links
        stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for match in LINK_RE.finditer(stripped):
            destination = match.group(1).strip()
            parts = destination.split(maxsplit=1)
            # A second bare filename is not a Markdown link title.
            if not parts or (len(parts) > 1 and not parts[1].startswith(('"', "'", "("))):
                rel = md_file.relative_to(root)
                errors.append(f"{rel}: malformed link destination {destination!r}")
                continue
            raw_target = parts[0]
            if raw_target.startswith(("http://", "https://", "mailto:")):
                continue
            path_part, _, anchor_part = raw_target.partition("#")
            target_path = (md_file.parent / path_part).resolve() if path_part else md_file.resolve()
            if not target_path.exists():
                rel = md_file.relative_to(root)
                errors.append(f"{rel}: broken link target '{raw_target}'")
                continue
            if anchor_part and target_path.suffix.lower() == ".md":
                if target_path not in anchor_cache:
                    anchor_cache[target_path] = collect_anchors(
                        target_path.read_text(encoding="utf-8")
                    )
                if anchor_part.lower() not in anchor_cache[target_path]:
                    rel = md_file.relative_to(root)
                    errors.append(
                        f"{rel}: missing heading anchor '#{anchor_part}' in '{target_path.relative_to(root)}'"
                    )
    return errors


def check_readme_layout(root: Path) -> list[str]:
    readme = (root / "README.md").read_text(encoding="utf-8")
    match = re.search(
        r"## Repository Layout\s+```text\n(.*?)\n```",
        readme,
        flags=re.DOTALL,
    )
    if not match:
        return ["README.md is missing a ```text block under '## Repository Layout'."]
    listed = {line.strip() for line in match.group(1).splitlines() if line.strip()}

    errors: list[str] = []
    for rel_str in sorted(listed):
        if not (root / rel_str).exists():
            errors.append(f"README Repository Layout lists missing file: {rel_str}")

    proc = subprocess.run(
        ["git", "-C", str(root), "ls-files"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode == 0:
        tracked = {line.strip() for line in proc.stdout.splitlines() if line.strip()}
        unlisted = tracked - listed
        for rel_str in sorted(unlisted):
            errors.append(f"Tracked file missing from README Repository Layout: {rel_str}")
    return errors


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    skill_path = root / "SKILL.md"
    if not skill_path.exists():
        print(f"ERROR: SKILL.md not found in {root}", file=sys.stderr)
        return 1

    errors: list[str] = []
    errors.extend(check_frontmatter(skill_path))
    errors.extend(check_markdown_links(root))
    errors.extend(check_readme_layout(root))

    if errors:
        print("Validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("Validation passed: SKILL.md frontmatter, Markdown links, and README layout are consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
