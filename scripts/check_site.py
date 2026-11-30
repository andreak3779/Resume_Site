#!/usr/bin/env python3
"""Check the site before it is published: the data files, and no contact details under site/.

Usage: python3 scripts/check_site.py [repository folder]

Exit status 1 stops the deploy. A finding names the file, place and kind, never the matched
text, because the build log is public.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

from jsonschema import Draft202012Validator

COURSES = "site/data/courses.json"
# Each data file, its schema and the version the site understands: site/scripts/index.js reads the
# courses and scripts/render_resume.py the resume. Raise a version here and there together.
DATA_FILES = (
    (COURSES, "schemas/courses.schema.json", 1),
    ("site/data/resume.json", "schemas/resume.schema.json", 1),
)

CONTACT_PATTERNS = {
    "email address": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "phone number": re.compile(
        r"(?<![0-9.\-+()])(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}(?![0-9])"
    ),
    "mail or telephone link": re.compile(r"\b(?:mailto|tel):", re.IGNORECASE),
}
# Hands-on lab links end in a UUID, and a run of its digits can look like a phone number.
UUID = re.compile(r"(?<![0-9a-f])[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}(?![0-9a-f])", re.I)


def data_problems(root: Path) -> list[str]:
    """What is wrong with the data files, judged by their schemas."""
    problems: list[str] = []
    for data_name, schema_name, version in DATA_FILES:
        try:
            schema = json.loads((root / schema_name).read_text(encoding="utf-8"))
            data = json.loads((root / data_name).read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            problems.append(f"cannot read {data_name} or its schema: {error}")
            continue
        Draft202012Validator.check_schema(schema)
        broken = [
            f"{data_name} at {error.json_path}: breaks the schema rule {error.validator!r}"
            for error in Draft202012Validator(schema).iter_errors(data)
        ]
        problems += broken
        if broken:
            continue
        if data["schema_version"] != version:
            problems.append(f"{data_name}: the site understands version {version} only")
        if data_name == COURSES:
            # JSON Schema cannot require this, and the page uses each id once.
            repeated = [i for i, n in Counter(t["id"] for t in data["topics"]).items() if n > 1]
            if repeated:
                problems.append(
                    f"{data_name}: topic ids used more than once: {', '.join(sorted(repeated))}"
                )
    return problems


def contact_problems(root: Path) -> list[str]:
    """Every line of a published file that looks like it holds contact details."""
    problems: list[str] = []
    for path in sorted((root / "site").rglob("*")):
        if not path.is_file():
            continue
        name = path.relative_to(root).as_posix()
        try:
            text = path.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            print(f"note: {name} is not text, so it was not checked")
            continue
        ids = [found.span() for found in UUID.finditer(text)]
        for kind, pattern in CONTACT_PATTERNS.items():
            for found in pattern.finditer(text):
                if any(start <= found.start() and found.end() <= end for start, end in ids):
                    continue
                line = text.count("\n", 0, found.start()) + 1
                problems.append(f"{name}:{line}: {kind}")
    return problems


def main(argv: list[str]) -> int:
    root = Path(argv[0]) if argv else Path(__file__).resolve().parents[1]
    if not (root / "site" / "index.html").is_file():
        print(f"ERROR: {root} has no site/index.html")
        return 1
    problems = data_problems(root) + contact_problems(root)
    for problem in problems:
        print(f"ERROR: {problem}")
    if problems:
        print(f"{len(problems)} problem(s); the site will not be published")
        return 1
    topics = json.loads((root / COURSES).read_text(encoding="utf-8"))["topics"]
    print(
        f"ok: the resume data, and {sum(len(t['items']) for t in topics)} courses and labs "
        f"in {len(topics)} topics"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
