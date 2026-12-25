#!/usr/bin/env python3
"""Validate the Pro Kit manifest, included files, examples, and buyer navigation.

Run from any directory:
    python pro-kit/scripts/validate_pro_kit.py
Only Python's standard library is required.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "pro-kit" / "templates" / "product-release-manifest.json"
README = ROOT / "pro-kit" / "README.zh-CN.md"

REQUIRED_PATHS = {
    "pro-kit/README.zh-CN.md",
    "pro-kit/legal/PRO-COMMERCIAL-USE-NOTES.zh-CN.md",
    "pro-kit/POLICIES/SUPPORT-AND-UPDATES.zh-CN.md",
    "pro-kit/POLICIES/PRODUCT-DATA-PRIVACY-GUIDE.zh-CN.md",
    "pro-kit/templates/defect-and-feedback-report.zh-CN.md",
    "pro-kit/qa/pro-kit-acceptance-tests.zh-CN.md",
    "pro-kit/qa/manual-acceptance-run-sheet.zh-CN.md",
}

EXAMPLE_REQUIREMENTS = {
    "fictional-usb-hub-case.zh-CN.md": ("虚构", "Claim audit", "FAQ"),
    "fictional-home-storage-case.zh-CN.md": ("虚构", "Claim audit", "FAQ"),
    "fictional-apparel-case.zh-CN.md": ("虚构", "Claim audit", "FAQ"),
    "fictional-electronics-accessory-case.zh-CN.md": ("虚构", "Claim audit", "FAQ"),
}

errors: list[str] = []
warnings: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def main() -> int:
    if not MANIFEST.is_file():
        print(f"ERROR: manifest missing: {MANIFEST.relative_to(ROOT)}")
        return 1

    try:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot parse manifest: {exc}")
        return 1

    paths = manifest.get("included_paths")
    if not isinstance(paths, list) or not paths:
        fail("included_paths must be a non-empty JSON array")
        paths = []

    seen: set[str] = set()
    for item in paths:
        if not isinstance(item, str) or not item.strip():
            fail(f"invalid included_paths entry: {item!r}")
            continue
        if item in seen:
            fail(f"duplicate manifest path: {item}")
        seen.add(item)
        candidate = (ROOT / item).resolve()
        if ROOT.resolve() not in candidate.parents and candidate != ROOT.resolve():
            fail(f"path escapes repository root: {item}")
        elif not candidate.is_file():
            fail(f"manifest path does not exist: {item}")

    for required in sorted(REQUIRED_PATHS):
        if required not in seen:
            fail(f"required buyer asset missing from manifest: {required}")

    verification = manifest.get("verification", {})
    if not isinstance(verification, dict):
        fail("verification must be a JSON object")
    else:
        for key in ("target_client_installation", "manual_acceptance",
                    "marketplace_category_eligibility", "native_digital_delivery"):
            value = verification.get(key)
            if value not in {"NOT_RUN", "NOT_VERIFIED", "BLOCKED",
                             "PASS_WITH_EVIDENCE", "FAIL"}:
                fail(f"verification.{key} has invalid or missing state: {value!r}")
            if value == "PASS_WITH_EVIDENCE":
                warnings.append(
                    f"verification.{key} claims PASS_WITH_EVIDENCE; ensure evidence is committed"
                )

    if manifest.get("release_status") == "released":
        if manifest.get("release_date") in (None, ""):
            fail("released manifest must include release_date")
        if any(verification.get(k) in {"NOT_RUN", "NOT_VERIFIED", "BLOCKED", "FAIL"}
               for k in ("target_client_installation", "manual_acceptance",
                         "marketplace_category_eligibility", "native_digital_delivery")):
            fail("release_status is released while a release gate remains unverified")

    if not README.is_file():
        fail("Pro Kit README is missing")
    else:
        readme = README.read_text(encoding="utf-8")
        for rel in re.findall(r"\]\(([^)]+)\)", readme):
            if rel.startswith(("https://", "http://", "#", "mailto:")):
                continue
            target = (README.parent / rel.split("#", 1)[0]).resolve()
            if not target.is_file():
                fail(f"README link target does not exist: {rel}")

    for filename, markers in EXAMPLE_REQUIREMENTS.items():
        path = ROOT / "pro-kit" / "examples" / filename
        if not path.is_file():
            fail(f"required fictional example missing: {path.relative_to(ROOT)}")
            continue
        body = path.read_text(encoding="utf-8")
        for marker in markers:
            if marker.casefold() not in body.casefold():
                fail(f"{filename} is missing required section/marker: {marker}")

    tests = ROOT / "pro-kit" / "qa" / "pro-kit-acceptance-tests.zh-CN.md"
    if tests.is_file():
        test_text = tests.read_text(encoding="utf-8")
        ids = re.findall(r"^\|\s*(P\d{2})\s*\|", test_text, flags=re.M)
        if len(ids) != 15 or len(set(ids)) != len(ids):
            fail(f"acceptance test matrix expected 15 unique P01-P15 rows; found {len(ids)}")
        expected = {f"P{i:02d}" for i in range(1, 16)}
        if set(ids) != expected:
            fail("acceptance test IDs must be exactly P01 through P15")

    run_sheet = ROOT / "pro-kit" / "qa" / "manual-acceptance-run-sheet.zh-CN.md"
    if run_sheet.is_file():
        sheet = run_sheet.read_text(encoding="utf-8")
        ids = re.findall(r"^\|\s*(T\d{2})\s*\|", sheet, flags=re.M)
        if len(ids) != 15 or set(ids) != {f"T{i:02d}" for i in range(1, 16)}:
            fail("manual run sheet must contain exactly T01 through T15")

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print(f"Pro Kit validation FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1

    print(
        f"Pro Kit validation PASSED: {len(paths)} manifest entries, "
        f"{len(EXAMPLE_REQUIREMENTS)} fictional examples, README links, and QA IDs checked."
    )
    print("This is a repository structure check only; it does not run the Skill or prove marketplace eligibility.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
