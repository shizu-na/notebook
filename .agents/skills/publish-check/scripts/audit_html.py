#!/usr/bin/env python3
"""Audit Markdown sources and their MkDocs-generated HTML pages."""

import pathlib
import re
import sys
import xml.etree.ElementTree as ET

FORBIDDEN_WORDS = [
    "——",
    "――",
    "極めて",
    "圧倒的",
    "完璧に",
    "の罠",
    "王道",
    "功罪",
    "★",
]


def md_to_html_path(md_path: pathlib.Path) -> pathlib.Path:
    parts = md_path.parts
    if parts and parts[0] == "docs":
        rel = pathlib.Path(*parts[1:])
    else:
        rel = md_path
    if rel.name == "index.md":
        return pathlib.Path("site") / rel.parent / "index.html"
    return pathlib.Path("site") / rel.with_suffix("") / "index.html"


def audit_file(md_path: pathlib.Path) -> int:
    errors = 0
    if not md_path.exists():
        print(f"[ERROR] File not found: {md_path}")
        return 1

    raw = md_path.read_bytes()
    crlf = raw.count(b"\r\n")
    text = raw.decode("utf-8")

    forbidden_hits = {w: text.count(w) for w in FORBIDDEN_WORDS if w in text}

    svgs = re.findall(r"<svg[\s\S]*?</svg>", text)
    svg_errors = []
    for idx, svg in enumerate(svgs, 1):
        try:
            ET.fromstring(svg)
        except ET.ParseError as exc:
            svg_errors.append(f"SVG#{idx}: {exc}")

    html_path = md_to_html_path(md_path)
    if not html_path.exists():
        print(f"[ERROR] Built HTML not found (run mkdocs build --strict first): {html_path}")
        return 1

    html = html_path.read_text(encoding="utf-8")
    m = re.search(r"<article[\s\S]*?</article>", html)
    body = m.group(0) if m else html
    no_code = re.sub(r"<(code|pre)[\s\S]*?</\1>", "", body)
    unconv_bold = re.findall(r"\*\*[^\*]+\*\*", no_code)
    math_gt = re.findall(r"\\\[[^\]]*&gt;[^\]]*\\\]", body)
    d_open = len(re.findall(r"<details\b", body))
    d_close = body.count("</details>")
    figs = sorted(set(re.findall(r"図[0-9A-Za-z]+-[0-9A-Za-z-]+", body)))

    if crlf > 0 or forbidden_hits or svg_errors or unconv_bold or math_gt or d_open != d_close:
        errors += 1

    status = "OK" if errors == 0 else "NG"
    print(
        f"[{status}] {md_path} | lines={len(text.splitlines())} | CRLF={crlf} | "
        f"SVGs={len(svgs)}(err={len(svg_errors)}) | details={d_open}/{d_close} | "
        f"unconv_bold={len(unconv_bold)} | math_gt={len(math_gt)} | forbidden={forbidden_hits}"
    )
    if figs:
        print(f"       figs: {figs}")
    if svg_errors:
        print(f"       svg_errors: {svg_errors}")
    if unconv_bold:
        print(f"       unconv_bold_samples: {unconv_bold[:3]}")
    return errors


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python audit_html.py <docs/.../file.md> [...]")
        return 2

    total_errors = 0
    for arg in argv[1:]:
        p = pathlib.Path(arg)
        if p.is_dir():
            for md in sorted(p.rglob("*.md")):
                total_errors += audit_file(md)
        else:
            total_errors += audit_file(p)
    return 1 if total_errors > 0 else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
