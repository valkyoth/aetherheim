#!/usr/bin/env python3
"""Validate that every release milestone is a complete pentest handoff."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from workspace_version import RELEASE, version_key

HEADING = re.compile(r"^### v(\S+) — (.+)$", re.MULTILINE)
REQUIRED = ("Status:", "Prerequisites:", "Goal:", "Deliverables:", "Verification:", "Exit criteria:")


def validate(text: str) -> list[str]:
    errors: list[str] = []
    matches = list(HEADING.finditer(text))
    if not matches:
        return ["release plan contains no version milestones"]
    if len(matches) != len(re.findall(r"^### ", text, re.MULTILINE)):
        errors.append("malformed milestone heading")
    seen: set[str] = set()
    previous = None
    for index, match in enumerate(matches):
        version = match.group(1)
        if not RELEASE.fullmatch(version):
            errors.append(f"invalid version {version}")
            continue
        if version in seen:
            errors.append(f"v{version}: duplicate milestone")
        current = version_key(version)
        if previous is not None and current <= previous:
            errors.append(f"v{version}: version order")
        previous = current
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        section = text[match.end():end].split("\n## ", 1)[0].strip()
        headers = list(re.finditer(r"^(" + "|".join(REQUIRED) + ")", section, re.MULTILINE))
        labels = [header.group() for header in headers]
        if labels != list(REQUIRED):
            errors.extend(f"v{version}: missing {key}" for key in REQUIRED if key not in labels)
            errors.append(f"v{version}: duplicate or out of order sections")
            continue
        values = {}
        for pos, header in enumerate(headers):
            limit = headers[pos + 1].start() if pos + 1 < len(headers) else len(section)
            value = section[header.end():limit].strip()
            if not value:
                errors.append(f"v{version}: empty {header.group()}")
            values[header.group()] = value
        deps = values["Prerequisites:"].split(", ")
        if index == 0:
            if deps != ["none"]:
                errors.append("first milestone must have no prerequisites")
        elif len(set(deps)) != len(deps) or any(
            not dep.startswith("v") or dep[1:] not in seen for dep in deps
        ):
            errors.append(f"v{version}: duplicate, forward or unknown prerequisite")
        stop = f"- `v{version} implementation stop reached. Run pentest for this exact commit.`"
        if not section.endswith(stop) or section.count("implementation stop reached") != 1:
            errors.append(f"v{version}: missing unique final pentest stop")
        for label in ("Deliverables:", "Verification:", "Exit criteria:"):
            content = values[label].removesuffix(stop).strip()
            if not re.search(r"^- (?!Run the inherited|The stated behavior)\S", content, re.M):
                errors.append(f"v{version}: missing specific {label}")
        seen.add(version)
    return errors


def validate_guide(plan: str, guide: str) -> list[str]:
    """Keep the linked phase index aligned with the detailed milestones."""
    expected = []
    for section in re.split(r"^## ", plan, flags=re.M)[1:]:
        name, _, body = section.partition("\n")
        versions = [match.group(1) for match in HEADING.finditer(body)]
        if versions:
            anchor = name.lower().replace(" ", "-")
            expected.append((name, anchor, versions[0], versions[-1]))
    rows = re.findall(
        r"^\| \[([^\]]+)\]\(RELEASE_PLAN\.md#([^)]+)\) \| `([^`]+)` – `([^`]+)` \|$",
        guide, re.M,
    )
    if not expected or rows != expected:
        return ["VERSION_PLAN.md phase links or version ranges differ from RELEASE_PLAN.md"]
    return []


def main() -> int:
    plan = Path(__file__).resolve().parents[1] / "docs/RELEASE_PLAN.md"
    contents = plan.read_text(encoding="utf-8")
    guide = plan.with_name("VERSION_PLAN.md").read_text(encoding="utf-8")
    errors = validate(contents) + validate_guide(contents, guide)
    if errors:
        print("release plan violations:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("release plan milestones and version guide ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
