#!/usr/bin/env python3
"""Lint the Zettelkasten vault without external dependencies."""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path


EXPECTED = {
    "notes": ("note", ["type", "status", "created", "updated", "related"]),
    "people": (
        "person",
        [
            "type",
            "name",
            "role",
            "company",
            "focus",
            "met_at",
            "met_on",
            "intro_by",
            "last_contact",
            "cadence",
            "next_action",
            "related_people",
            "related_concepts",
            "links",
        ],
    ),
    "sources": (
        "source",
        ["type", "title", "author", "year", "medium", "url", "status", "rating", "raw"],
    ),
    "concepts": (
        "concept",
        ["type", "aliases", "maintained_by", "last_lint", "sources", "related_concepts"],
    ),
    "projects": ("project", ["type", "status", "started", "ended", "stakeholders"]),
    "synthesis": ("synthesis", ["type", "question", "last_updated", "draws_from"]),
}

SKIP_DIRS = {".git", ".obsidian", ".trash"}
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`]*`")
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")


def strip_code(text: str) -> str:
    text = FENCE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", text)


def md_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        files.append(path)
    return sorted(files)


def parse_frontmatter(path: Path) -> tuple[dict[str, str], list[str]]:
    text = path.read_text(errors="replace")
    if not text.startswith("---\n"):
        return {}, ["missing frontmatter"]
    try:
        end = text.index("\n---", 4)
    except ValueError:
        return {}, ["unterminated frontmatter"]

    data: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line or line.startswith((" ", "\t", "-")):
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data, []


def extract_links(path: Path) -> list[str]:
    text = strip_code(path.read_text(errors="replace"))
    return [match.group(1).strip() for match in LINK_RE.finditer(text)]


def format_list(title: str, items: list[str]) -> int:
    print(f"\n{title}: {len(items)}")
    for item in items:
        print(f"  - {item}")
    return len(items)


def cadence_days(cadence: str) -> int | None:
    return {
        "weekly": 7,
        "monthly": 30,
        "quarterly": 90,
        "yearly": 365,
    }.get(cadence)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Vault root, default: current directory")
    parser.add_argument("--today", default=None, help="Override today's date as YYYY-MM-DD")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    today = date.fromisoformat(args.today) if args.today else date.today()
    paths = md_files(root)
    relative = {path: path.relative_to(root).as_posix() for path in paths}

    full_targets = {path.with_suffix("").relative_to(root).as_posix() for path in paths}
    by_stem: dict[str, list[Path]] = {}
    for path in paths:
        by_stem.setdefault(path.stem, []).append(path)

    broken_links: list[str] = []
    inbound = {path: 0 for path in paths}
    outbound = {path: 0 for path in paths}
    for path in paths:
        for target in extract_links(path):
            outbound[path] += 1
            if target in full_targets:
                resolved = [
                    candidate
                    for candidate in paths
                    if candidate.with_suffix("").relative_to(root).as_posix() == target
                ]
            elif target in by_stem:
                resolved = by_stem[target]
            else:
                broken_links.append(f"{relative[path]} -> [[{target}]]")
                continue
            for candidate in resolved:
                inbound[candidate] += 1

    frontmatter_issues: list[str] = []
    empty_started: list[str] = []
    for path in paths:
        rel = relative[path]
        top = path.relative_to(root).parts[0]
        if top not in EXPECTED:
            continue
        data, issues = parse_frontmatter(path)
        if issues:
            frontmatter_issues.extend(f"{rel}: {issue}" for issue in issues)
            continue
        expected_type, required = EXPECTED[top]
        if data.get("type") != expected_type:
            frontmatter_issues.append(f"{rel}: type is {data.get('type')!r}, expected {expected_type!r}")
        for key in required:
            if key not in data:
                frontmatter_issues.append(f"{rel}: missing key {key}")
        if top == "projects" and data.get("started") in {"", '""'}:
            empty_started.append(f"{rel}: started is empty")

    index_missing: list[str] = []
    index_path = root / "_index.md"
    index_links = set(extract_links(index_path)) if index_path.exists() else set()
    for path in paths:
        rel_parts = path.relative_to(root).parts
        if rel_parts[0] not in EXPECTED:
            continue
        target = path.with_suffix("").relative_to(root).as_posix()
        if path.stem not in index_links and target not in index_links:
            index_missing.append(relative[path])

    duplicate_basenames = [
        f"{stem}: {', '.join(relative[path] for path in matches)}"
        for stem, matches in sorted(by_stem.items())
        if len(matches) > 1
    ]

    stale_inbox: list[str] = []
    inbox_dir = root / "inbox"
    if inbox_dir.exists():
        for path in sorted(inbox_dir.glob("*.md")):
            age = (today - date.fromtimestamp(path.stat().st_mtime)).days
            if age > 14:
                stale_inbox.append(f"{path.relative_to(root).as_posix()}: {age} days old")

    stale_concepts: list[str] = []
    concepts_dir = root / "concepts"
    if concepts_dir.exists():
        for path in sorted(concepts_dir.glob("*.md")):
            data, issues = parse_frontmatter(path)
            if issues:
                continue
            lint_date = data.get("last_lint", "")
            if DATE_RE.fullmatch(lint_date):
                age = (today - date.fromisoformat(lint_date)).days
                if age > 90:
                    stale_concepts.append(f"{path.relative_to(root).as_posix()}: last_lint {lint_date} ({age} days)")

    empty_files = [
        relative[path]
        for path in paths
        if path.stat().st_size == 0 and path.name != ".gitkeep"
    ]

    overdue_people: list[str] = []
    people_dir = root / "people"
    if people_dir.exists():
        for path in sorted(people_dir.glob("*.md")):
            data, issues = parse_frontmatter(path)
            if issues:
                continue
            days = cadence_days(data.get("cadence", ""))
            last_contact = data.get("last_contact", "")
            if days and DATE_RE.fullmatch(last_contact):
                age = (today - date.fromisoformat(last_contact)).days
                if age > days:
                    overdue_people.append(f"{path.relative_to(root).as_posix()}: {age} days since contact")

    counts = {key: 0 for key in list(EXPECTED) + ["daily", "inbox", "raw"]}
    for path in paths:
        top = path.relative_to(root).parts[0]
        if top in counts:
            counts[top] += 1

    print("Vault counts")
    for key, count in counts.items():
        print(f"  {key}: {count}")

    failures = 0
    failures += format_list("Broken wikilinks", broken_links)
    failures += format_list("Frontmatter issues", frontmatter_issues)
    failures += format_list("Empty project start dates", empty_started)
    failures += format_list("Index drift", index_missing)
    failures += format_list("Duplicate basenames", duplicate_basenames)
    failures += format_list("Empty files", empty_files)
    failures += format_list("Stale inbox files", stale_inbox)
    format_list("Stale concepts", stale_concepts)
    format_list("Overdue people cadence", overdue_people)

    if failures:
        print(f"\nFAIL: {failures} actionable issue(s)")
        return 1
    print("\nPASS: no actionable vault issues")
    return 0


if __name__ == "__main__":
    sys.exit(main())

