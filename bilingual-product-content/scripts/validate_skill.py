#!/usr/bin/env python3
"""Dependency-free structural checks for the packaged Agent Skill."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL_FILE = ROOT / "SKILL.md"
errors = []


def fail(message: str) -> None:
    errors.append(message)


if not SKILL_FILE.is_file():
    fail("Missing SKILL.md")

if not errors:
    content = SKILL_FILE.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")

    parts = content.split("---", 2)
    if len(parts) < 3:
        fail("SKILL.md frontmatter closing delimiter is missing")
        frontmatter = ""
        body = ""
    else:
        frontmatter = parts[1]
        body = parts[2]

    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", frontmatter, re.M)
    desc_match = re.search(r"^description:\s*(.+)$", frontmatter, re.M)
    license_match = re.search(r"^license:\s*(\S+)\s*$", frontmatter, re.M)

    if not name_match:
        fail("Frontmatter must contain a valid lowercase name")
    else:
        name = name_match.group(1)
        if len(name) > 64 or name.startswith("-") or name.endswith("-") or "--" in name:
            fail("Skill name violates Agent Skills naming constraints")
        if ROOT.name != name:
            fail(f"Folder name '{ROOT.name}' does not match frontmatter name '{name}'")

    if not desc_match:
        fail("Frontmatter must contain a non-empty description")
    elif len(desc_match.group(1).strip()) > 1024:
        fail("Description exceeds 1024 characters")

    if not license_match:
        fail("Frontmatter must declare the bundled license")

    if len(content.splitlines()) > 500:
        fail("SKILL.md exceeds the recommended 500-line limit")

    if not (ROOT / "LICENSE").is_file():
        fail("Missing bundled LICENSE")
    if not (ROOT / "README.md").is_file():
        fail("Missing package README")
    if not (ROOT / "tests" / "test-cases.md").is_file():
        fail("Missing manual test cases")
    if not (ROOT / "tests" / "test-coverage-map.md").is_file():
        fail("Missing manual test coverage map")
    if not (ROOT / "examples" / "launch-pack-example.md").is_file():
        fail("Missing full launch-pack example")
    if not (ROOT / "examples" / "variant-safe-batch-example.md").is_file():
        fail("Missing variant-safe batch example")

    references = re.findall(r"`(references/[^\`]+)`", body)
    for relative in references:
        if not (ROOT / relative).is_file():
            fail(f"Referenced file does not exist: {relative}")

    test_text = (ROOT / "tests" / "test-cases.md").read_text(encoding="utf-8") if (ROOT / "tests" / "test-cases.md").is_file() else ""
    cases = re.findall(r"^## Case \d+\b", test_text, re.M)
    if len(cases) < 10:
        fail(f"Expected at least 10 manual test cases, found {len(cases)}")

    sample = ROOT / "examples" / "sample-product.md"
    if sample.is_file() and "| VERIFIED |" in sample.read_text(encoding="utf-8"):
        fail("Sample fact ledger uses stale VERIFIED status; use SUPPLIED")

    for markdown_file in ROOT.rglob("*.md"):
        if "\\n" in markdown_file.read_text(encoding="utf-8"):
            fail(f"Literal escaped newline found in Markdown file: {markdown_file.relative_to(ROOT)}")

if errors:
    print("Skill validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"Skill validation passed: {ROOT.name}")
