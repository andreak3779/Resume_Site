#!/usr/bin/env python3
"""Write the resume in site/data/resume.json into site/index.html.

Usage:
    python3 scripts/render_resume.py           rewrite the marked blocks of the page
    python3 scripts/render_resume.py --check   fail if the page does not match the data

Everything between ``<!-- resume:NAME -->`` and ``<!-- /resume:NAME -->`` is generated: change
the data (see the README), not those blocks. The result is committed, so the site is still plain
static files. No dependencies.
"""

from __future__ import annotations

import argparse
import datetime
import html
import json
import re
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

SITE_URL = "https://andreak3779.github.io/Resume_Site/"
PAGE = "site/index.html"
DATA = "site/data/resume.json"
SCHEMA_VERSION = 1
BLOCK = re.compile(
    r"^(?P<indent>[ \t]*)<!-- resume:(?P<name>[a-z-]+) -->\n"
    r"(?P<body>.*?)"
    r"^[ \t]*<!-- /resume:(?P=name) -->$",
    re.MULTILINE | re.DOTALL,
)

Data = dict[str, Any]


class RenderError(Exception):
    """The page or the data cannot be used."""


def text(value: str) -> str:
    """Data as one line of text, safe inside an element or a quoted attribute."""
    return html.escape(" ".join(value.split()), quote=True)


def link(url: str, label: str) -> str:
    if not url.startswith("https://"):
        raise RenderError(f"not an https address: {url!r}")
    return f'<a href="{text(url)}" target="_blank" rel="noopener">{text(label)}</a>'


def card(title: str, body: list[str], extra: str = "") -> list[str]:
    return [
        f'<div class="content-card{extra}">',
        f'  <h2 class="section-title">{text(title)}</h2>',
        *(f"  {line}" for line in body),
        "</div>",
    ]


def items(css: str, values: list[str]) -> list[str]:
    return [f'<ul class="{css}">', *(f"  <li>{text(v)}</li>" for v in values), "</ul>"]


# -- one function per block --------------------------------------------------------------------


def head(data: Data) -> list[str]:
    name, headline = text(data["name"]), text(data["headline"])
    parts = [p.strip().rstrip(".") for p in (data["headline"], data["tagline"]) if p.strip()]
    description = text(". ".join(parts) + ".")
    return [
        f"<title>{name} | Resume</title>",
        f'<meta name="description" content="{description}" />',
        f'<link rel="canonical" href="{SITE_URL}" />',
        '<link rel="icon" href="favicon.svg" type="image/svg+xml" />',
        '<meta property="og:type" content="website" />',
        f'<meta property="og:url" content="{SITE_URL}" />',
        f'<meta property="og:title" content="{name} | {headline}" />',
        f'<meta property="og:description" content="{description}" />',
        '<meta name="twitter:card" content="summary" />',
    ]


def intro(data: Data) -> list[str]:
    lines = [f'<h1 class="display-5 fw-semibold mb-2">{text(data["name"])}</h1>']
    if data["tagline"]:
        lines.append(f'<p class="hero-tagline mb-3">{text(data["tagline"])}</p>')
    lines.append(f'<p class="hero-title mb-0">{text(data["headline"])}</p>')
    return lines


def contact(data: Data) -> list[str]:
    links = data["links"]
    return [
        f"<li>{link(links[key], label)}</li>"
        for key, label in (("linkedin", "LinkedIn"), ("github", "GitHub"))
        if links[key]
    ]


def home(data: Data) -> list[str]:
    lines: list[str] = []
    if data["highlights"]:
        lines += card("Highlights", items("highlight-list", data["highlights"]), " intro-card")
    if data["cards"]:
        width = 12 // min(len(data["cards"]), 3)
        lines.append('<div class="row g-4 mt-1 home-cards">')
        for entry in data["cards"]:
            lines += [
                f'  <div class="col-lg-{width}">',
                '    <div class="content-card stat-card h-100">',
                f'      <p class="stat-label">{text(entry["label"])}</p>',
                f'      <p class="stat-value">{text(entry["value"])}</p>',
                f'      <p class="stat-text mb-0">{text(entry["text"])}</p>',
                "    </div>",
                "  </div>",
            ]
        lines.append("</div>")
    paragraphs = [p for p in data["summary"].split("\n\n") if p.strip()]
    if paragraphs:
        body = [f"<p>{text(p)}</p>" for p in paragraphs]
        lines += card("Summary", body, " mt-4 summary-card")
    return lines


def skills(data: Data) -> list[str]:
    groups = data["skills"]
    body = ['<div class="row g-4">']
    for index, group in enumerate(groups):
        # Three to a row; a last row of two shares the width.
        wide = len(groups) % 3 == 2 and index >= len(groups) - 2
        body += [
            f'  <div class="col-md-6 col-xl-{6 if wide else 4}">',
            '    <div class="skill-group">',
            f"      <h3>{text(group['category'])}</h3>",
            '      <div class="pill-list">',
            *(f'        <span class="skill-pill">{text(s)}</span>' for s in group["items"]),
            "      </div>",
            "    </div>",
            "  </div>",
        ]
    body.append("</div>")
    return card("Technical Skills", body)


def experience(data: Data) -> list[str]:
    body: list[str] = []
    for index, role in enumerate(data["roles"]):
        last = " mb-0" if index == len(data["roles"]) - 1 else ""
        where = ", ".join(v for v in (role["company"], role["location"]) if v)
        body += [
            f'<article class="experience-entry{last}">',
            '  <div class="experience-heading">',
            "    <div>",
            f"      <h3>{text(role['title'])}</h3>",
        ]
        if where:
            body.append(f'      <p class="experience-company">{text(where)}</p>')
        body.append("    </div>")
        if role["dates"]:
            body.append(f'    <p class="experience-meta">{text(role["dates"])}</p>')
        body.append("  </div>")
        if role["bullets"]:
            body += [f"  {line}" for line in items("detail-list", role["bullets"])]
        body.append("</article>")
    return card("Experience", body)


def projects(data: Data) -> list[str]:
    body: list[str] = []
    for index, project in enumerate(data["projects"]):
        last = " mb-0" if index == len(data["projects"]) - 1 else ""
        body += [
            f'<article class="experience-entry{last}">',
            f"  <h3>{link(project['url'], project['name'])}</h3>",
            f'  <p class="mb-0">{text(project["description"])}</p>',
            "</article>",
        ]
    return card("Projects", body)


def certifications(data: Data) -> list[str]:
    if not data["certifications"]:
        return []
    entries = []
    for entry in data["certifications"]:
        line = text(entry["code"])
        if entry["date"]:
            when = datetime.date.fromisoformat(entry["date"])
            line += f", certified {when:%B %Y}"
        if entry["url"]:
            line += f" ({link(entry['url'], 'verify')})"
        entries.append(f"    <li>{line}</li>")
    return [
        '<div class="education-entry">',
        "  <h3>Certifications</h3>",
        '  <ul class="detail-list">',
        *entries,
        "  </ul>",
        "</div>",
    ]


def pluralsight_link(data: Data) -> list[str]:
    url = data["links"]["pluralsight"]
    return [link(url, "View Pluralsight Profile")] if url else []


def footer(data: Data) -> list[str]:
    lines = [f'<p class="mb-0">{text(data["name"])}</p>']
    if data["tagline"]:
        lines.append(f'<p class="mb-0">{text(data["tagline"])}</p>')
    return lines


BLOCKS: dict[str, Callable[[Data], list[str]]] = {
    "head": head,
    "intro": intro,
    "contact": contact,
    "home": home,
    "skills": skills,
    "experience": experience,
    "projects": projects,
    "certifications": certifications,
    "pluralsight-link": pluralsight_link,
    "footer": footer,
}


# -- the page ----------------------------------------------------------------------------------


def render(page: str, data: Data) -> str:
    """``page`` with every marked block rebuilt from ``data``."""
    if data.get("schema_version") != SCHEMA_VERSION:
        raise RenderError(
            f"{DATA} is version {data.get('schema_version')!r}; this script reads {SCHEMA_VERSION}"
        )
    found = [match["name"] for match in BLOCK.finditer(page)]
    markers = len(re.findall(r"<!-- /?resume:", page))
    if sorted(found) != sorted(BLOCKS) or markers != 2 * len(BLOCKS):
        raise RenderError(
            f"{PAGE} must mark each of these blocks exactly once: {', '.join(BLOCKS)}"
        )

    def rebuild(match: re.Match[str]) -> str:
        indent, name = match["indent"], match["name"]
        body = "".join(f"{indent}{line}\n" for line in BLOCKS[name](data))
        return f"{indent}<!-- resume:{name} -->\n{body}{indent}<!-- /resume:{name} -->"

    try:
        return BLOCK.sub(rebuild, page)
    except (KeyError, TypeError, AttributeError, ValueError) as error:
        raise RenderError(f"{DATA} does not have the expected shape: {error!r}") from error


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write resume.json into index.html")
    parser.add_argument("--check", action="store_true", help="Fail if the page is out of date")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    path = args.root / PAGE
    try:
        page = path.read_text(encoding="utf-8")
        data = json.loads((args.root / DATA).read_text(encoding="utf-8"))
        result = render(page, data)
    except (OSError, ValueError, RenderError) as error:
        print(f"ERROR: {error}")
        return 1
    if result == page:
        print(f"ok: {PAGE} matches {DATA}")
        return 0
    if args.check:
        before = {m["name"]: m["body"] for m in BLOCK.finditer(page)}
        stale = [m["name"] for m in BLOCK.finditer(result) if before[m["name"]] != m["body"]]
        print(f"ERROR: {PAGE} is out of date in: {', '.join(stale)}")
        print("Run: python3 scripts/render_resume.py")
        return 1
    path.write_text(result, encoding="utf-8")
    print(f"wrote {PAGE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
