"""Run from repository root. Only 'fix' writes articles."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import subprocess
import sys

from bs4 import BeautifulSoup
from mkdocs.config import load_config
from mkdocs.structure.files import get_files

import inspect_notes as checks
from fix_md import process_file
from link_refs import build_theme_index, process_article

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUT = ROOT / "output/verification"


def select(pages, targets, changed, everything):
    if everything:
        return list(pages)
    if changed:
        def git(*args):
            return subprocess.check_output(["git", *args, "-z", "--", "docs"]).decode().split("\0")
        names = git("diff", "--name-only", "--diff-filter=ACMRT", "HEAD") + git(
            "ls-files", "--others", "--exclude-standard")
        targets = [name for name in names if name.endswith(".md")]
    found = {}
    for name in targets:
        path = Path(name)
        path = (ROOT / path if path.parts[:1] == ("docs",) else DOCS / path).resolve()
        if not path.is_relative_to(DOCS):
            raise ValueError(f"docs 外の対象 {name}")
        matches = [key for key in pages if (DOCS / key).is_relative_to(path)]
        if not matches:
            raise ValueError(f"公開原稿に該当なし {name}")
        found.update(dict.fromkeys(matches))
    if not found:
        raise ValueError("対象の公開 Markdown がありません。共通ファイル変更時は代表ページを指定してください")
    return list(found)


def neighbors(pages):
    groups = defaultdict(list)
    for key in pages:
        path = Path(key)
        if checks.SECTION.fullmatch(path.stem):
            groups[path.parent.parent].append(key)
    result = {}
    for group in groups.values():
        group.sort(key=lambda key: tuple(map(int, Path(key).stem.split("-"))))
        result.update(zip(group, group[1:]))
    return result


def build(report):
    log = OUT / "build.log"
    with log.open("wb") as stream:
        result = subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict"],
                                stdout=stream, stderr=subprocess.STDOUT)
    if result.returncode:
        report("ERROR", f"strict build 失敗 {log}")
        return False
    return True


def run(args, emit):
    key = "site"

    def report(level, message):
        emit(level, f"{key}  {message}")

    config = load_config()
    pages = {f.src_uri: f for f in get_files(config).documentation_pages()}
    if args.action == "publication":
        checks.publication(config, pages, report)
        return len(pages)
    keys = select(pages, args.paths, args.changed, args.all)
    indices = {}
    if Path(args.work).name != args.work or args.work in ("", ".", ".."):
        raise ValueError("作業名は一つのフォルダ名にしてください")
    baseline = ROOT / ".work" / args.work / "before"
    if not baseline.resolve().is_relative_to(ROOT / ".work"):
        raise ValueError("作業名を確認してください")
    if args.action == "snapshot" and any((baseline / k).exists() for k in keys):
        raise ValueError("開始時の原稿は保存済みです。別作業には --work で別名を指定してください")
    for key in keys:
        path = DOCS / key
        saved = baseline / key
        if args.action == "snapshot":
            if not saved.resolve().is_relative_to(baseline.resolve()):
                raise ValueError(f"作業フォルダ外の保存先 {saved}")
            saved.parent.mkdir(parents=True, exist_ok=True)
            with saved.open("xb") as file:
                file.write(path.read_bytes())
        elif args.action == "compare":
            checks.compare(saved.read_text("utf8"), path.read_text("utf8"), report)
        elif args.action == "fix":
            if not path.resolve().is_relative_to(DOCS):
                raise ValueError(f"docs 外の原稿 {path}")
            before = path.read_bytes()
            process_file(path)
            if checks.SECTION.fullmatch(path.stem):
                theme = path.parent.parent
                if theme not in indices:
                    indices[theme] = build_theme_index(theme)
                process_article(path, indices[theme])
            if path.read_bytes() != before:
                print("更新", key)
        if args.action in ("fix", "check", "verify"):
            checks.source(path, report)
    if args.action in ("snapshot", "compare", "fix", "check"):
        return len(keys)
    if args.action == "verify":
        key = "site"
        if not build(report):
            return len(keys)
        checks.publication(config, pages, report)
    following = neighbors(pages)
    affected = list(dict.fromkeys(keys + [k for k, v in following.items() if v in keys]))
    for key in affected:
        html = Path(pages[key].abs_dest_path).read_text("utf8")
        if key in keys:
            dom = checks.article(html, Path(key).stem, report)
        else:
            dom = BeautifulSoup(html, "html.parser").article
        if dom and checks.SECTION.fullmatch(Path(key).stem):
            other = following.get(key)
            answers = None
            if other:
                answers = BeautifulSoup(Path(pages[other].abs_dest_path).read_text("utf8"),
                                        "html.parser").article
            checks.quiz(dom, answers, Path(key).stem, report)
    key = "site"
    if args.browser:
        from render_notes import render
        render([pages[k] for k in keys], OUT, report)
    elif args.action == "verify":
        report("SKIP", "画面検査は --browser で実行")
    return len(keys)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("check", "fix", "snapshot", "compare", "verify", "audit", "publication"))
    parser.add_argument("paths", nargs="*", help="docs/ 以下の記事・ディレクトリ")
    parser.add_argument("--changed", action="store_true", help="HEAD との差分と新規 Markdown")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--browser", action="store_true", help="verify/audit 後に Playwright で検査")
    parser.add_argument("--work", default="current", help="snapshot/compare 用の作業名")
    args = parser.parse_args()
    if Path.cwd() != ROOT:
        parser.error("リポジトリのルートで実行してください")
    if args.browser and args.action not in ("verify", "audit"):
        parser.error("--browser は verify/audit 専用")
    if args.action == "fix" and (not args.paths or args.all or args.changed):
        parser.error("fix は対象パスを明示してください")
    if sum(map(bool, (args.paths, args.changed, args.all))) != int(args.action != "publication"):
        parser.error("パス、--changed、--all のいずれかを指定（publication は指定不要）")
    OUT.mkdir(parents=True, exist_ok=True)
    issues = []

    def report(level, message):
        issues.append(dict(level=level, message=message))

    count = 0
    try:
        count = run(args, report)
    except (ValueError, OSError, ImportError, subprocess.CalledProcessError) as exc:
        report("ERROR", str(exc))
    totals = Counter(item["level"] for item in issues)
    issues.sort(key=lambda i: ["ERROR", "WARNING", "REVIEW", "SKIP"].index(i["level"]))
    for item in issues[:10]:
        print(item["level"], item["message"])
    data = dict(command=sys.argv[1:], pages=count, totals=totals, issues=issues)
    file = OUT / (args.action + ".json")
    file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf8")
    print(f"{args.action} {count} 件", dict(totals), file.relative_to(ROOT))
    return int(bool(totals["ERROR"]))


if __name__ == "__main__":
    sys.exit(main())
