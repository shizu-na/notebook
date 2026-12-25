"""Read-only checks. Keep uncertain editorial findings separate from build failures."""
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
from fix_md import find_unmatched_bold_lines, protect_code

FIG = re.compile(r"図\d+-\d+-\d+")
SECTION = re.compile(r"(\d+)-(\d+)")
STYLE = re.compile(r"——|――|極めて|圧倒的|完璧に|の罠|王道|功罪|★")


def source(path, report):
    raw = path.read_bytes()
    if b"\r" in raw:
        report("ERROR", "改行を LF に統一")
    text, _ = protect_code(raw.decode("utf8").replace("\r\n", "\n"))
    for n, _ in find_unmatched_bold_lines(text):
        report("WARNING", f"L{n} 太字の片割れ候補")
    for n, line in enumerate(text.splitlines(), 1):
        if match := STYLE.search(line):
            report("WARNING", f"L{n} 表現を確認 {match[0]}")
        if re.search(r"\\(?:boldsymbol|xleftrightarrow)\b", line):
            report("REVIEW", f"L{n} 数式の互換性・記号の意味")
    if SECTION.fullmatch(path.stem):
        if not re.search(r"^## " + re.escape(path.stem) + r"\.", text, re.M):
            report("WARNING", "節見出しとファイル名を照合")
    ids = []
    for i, match in enumerate(re.finditer(r"<svg\b.*?</svg>", text, re.S), 1):
        try:
            tree = ET.fromstring(match[0])
        except ET.ParseError as exc:
            report("ERROR", f"SVG {i} {exc}")
            continue
        ids.extend(node.attrib["id"] for node in tree.iter() if "id" in node.attrib)
        if not tree.get("viewBox") or not (tree.get("aria-hidden") == "true" or
                                            tree.get("aria-label") or tree.get("aria-labelledby")
                                            or tree.find("{*}title") is not None):
            report("WARNING", f"SVG {i} viewBox・代替説明を確認")
    if text.count("<svg") != text.count("</svg>"):
        report("ERROR", "SVG の開始・終了数が不一致")
    for key, count in Counter(ids).items():
        if count > 1:
            report("WARNING", f"SVG id 重複 {key}")


def article(html, stem, report):
    match = re.search(r"<article\b.*?</article>", html, re.S)
    if not match:
        report("ERROR", "article がありません")
        return
    body = match[0]
    if len(re.findall(r"<details\b", body)) != body.count("</details>"):
        report("ERROR", "details の開始・終了数が不一致")
    dom = BeautifulSoup(body, "html.parser")
    for tag in dom.select("pre,code,script,style,svg"):
        tag.decompose()
    for math in dom.select(".arithmatex"):
        if re.search(r"(?m)^\s*> ", math.get_text()):
            report("WARNING", "数式行頭の引用記号を確認")
        math.decompose()
    if "**" in dom.get_text():
        report("WARNING", "HTML に ** が残っています")
    if SECTION.fullmatch(stem):
        labels = []
        for i, figure in enumerate(dom.find_all("figure"), 1):
            cap = figure.find("figcaption")
            number = FIG.search(cap.get_text()) if cap else None
            if not number:
                report("WARNING", f"図 {i} に図番号または図注がありません")
            else:
                labels.append(number[0])
                if number[0] != f"図{stem}-{i}":
                    report("WARNING", f"図注順序 {i} 番目が {number[0]}")
            if cap:
                cap.decompose()
        refs = set(FIG.findall(dom.get_text()))
        for label, count in Counter(labels).items():
            if count > 1:
                report("ERROR", f"図注の番号が重複 {label}")
            if label not in refs:
                report("REVIEW", f"本文参照を確認 {label}")
        for label in sorted(refs - set(labels)):
            if label.startswith(f"図{stem}-"):
                report("WARNING", f"参照先の図注がありません {label}")
    return dom


def quiz(dom, following, stem, report):
    question = next((q for q in reversed(dom.find_all("blockquote"))
                     if "確認の問い" in q.get_text()), None)
    if not question or not question.ol:
        report("REVIEW", "確認の問いの形式・解答の所在を確認")
        return
    if following is None:
        report("REVIEW", "最終節の解答への導線を確認")
        return
    heading = following.find("h3")
    if not heading or f"前節（{stem}）" not in heading.get_text():
        report("REVIEW", "次節冒頭の解答見出しを確認")
        return
    answers = heading.find_next(["ol", "h2", "h3"])
    if not answers or answers.name != "ol":
        report("REVIEW", "次節の解答形式を確認")
        return
    a, b = (len(node.find_all("li", recursive=False)) for node in (question.ol, answers))
    if a != b:
        report("REVIEW", f"確認の問い {a} 問、次節の解答 {b} 件")


def inventory(text):
    clean, _ = protect_code(text)
    return Counter(re.findall(r"^#{2,6} .+|図\d+-\d+-\d+|https?://[^\s)]+|"
                              r"【(?:定義|命題|定理|証明|補題|コラム)[^】]*】", clean, re.M))


def compare(before, after, report):
    for key in (inventory(before) - inventory(after)):
        report("REVIEW", f"移設・改題・削除を確認 {key}")
    for name, pattern in [("数式", r"\$\$"), ("表", r"^\s*\|[- :|]+\|"),
                          ("Python", r"^\s*```python"), ("図", r"<figure\b")]:
        a, b = (len(re.findall(pattern, s, re.M)) for s in (before, after))
        if b < a:
            report("REVIEW", f"{name}の目印が減少 {a} → {b}")
    if before.split("【確認の問い】")[-1] != after.split("【確認の問い】")[-1] and "【確認の問い】" in before + after:
        report("REVIEW", "確認の問い以降に変更あり。次節の解答と照合")


def navigation(config, pages, report):
    def entries(node):
        if isinstance(node, str):
            yield node
        elif isinstance(node, (dict, list)):
            for item in node.values() if isinstance(node, dict) else node:
                yield from entries(item)

    nav = Counter(entries(config.nav))
    sections = Counter()
    for key in pages:
        if SECTION.fullmatch(Path(key).stem):
            sections[key.split("/")[0]] += 1
            if nav[key] != 1:
                report("WARNING", f"nav 掲載数 {nav[key]} {key}")
    home = (Path(config.docs_dir) / "index.md").read_text("utf8")
    readme = Path("README.md").read_text("utf8")
    if f"全{len(sections)}テーマ・{sum(sections.values())}節" not in readme:
        report("REVIEW", "README の公開テーマ・節数を確認")
    for theme, count in sections.items():
        card = next((s for s in home.split("</section>") if f"({theme}/index.md)" in s), "")
        row = next((s for s in readme.splitlines() if f"/{theme}/)" in s), "")
        for where, text in [("ホーム", card), ("README", row)]:
            if not re.search(rf"(?<!\d){count}\s*節", text):
                report("REVIEW", f"{where} {theme} の公開節数を確認（{count} 節）")


def publication(config, pages, report):
    import json
    site = Path(config.site_dir)
    navigation(config, pages, report)
    for page in pages.values():
        if not Path(page.abs_dest_path).is_file():
            report("ERROR", f"生成漏れ {page.src_uri}")
    excluded = config.exclude_docs
    if not excluded:
        return
    base = urlsplit(config.site_url).path

    def check(location):
        path = unquote(urlsplit(location).path).removeprefix(base).lstrip("/")
        if excluded.match_file(path) or excluded.match_file(path.rstrip("/") + "/index.md") or (
                path.endswith("/") and excluded.match_file(path[:-1] + ".md")):
            report("ERROR", f"除外対象が公開物に残存 {path}")

    for file in site.rglob("*.html"):
        check(file.relative_to(site).as_posix().removesuffix("index.html"))
    for doc in json.loads((site / "search/search_index.json").read_text("utf8"))["docs"]:
        check(doc["location"])
    for loc in ET.parse(site / "sitemap.xml").iterfind(".//{*}loc"):
        check(loc.text)
