"""Browser checks for generated pages. Serve only the local build via Playwright routing."""
import os
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright, Error

LAYOUT = """() => {
  const issues = [];
  if (document.documentElement.scrollWidth > innerWidth + 1) {
    const nodes = [...document.querySelectorAll("article *")].filter(n => {
      if (n.getBoundingClientRect().right <= innerWidth+1) return false;
      for (let p=n.parentElement; p && p.tagName!=="BODY"; p=p.parentElement)
        if (getComputedStyle(p).overflowX !== "visible") return false;
      return true;
    });
    const names = [...new Set(nodes.map(n=>n.tagName+"."+n.getAttribute("class")))];
    issues.push("ページ幅 "+document.documentElement.scrollWidth+"px はみ出し候補 "+names.slice(0,5));
  }
  for (const [i, svg] of [...document.querySelectorAll("article figure svg")].entries()) {
    const frame = svg.getBoundingClientRect();
    if (!frame.width) continue;
    const seen = [];
    for (const t of svg.querySelectorAll("text")) {
      const b = t.getBoundingClientRect();
      if (!b.width || getComputedStyle(t).visibility === "hidden") continue;
      const id = "SVG " + (i+1) + " " + t.textContent.slice(0,32);
      if (b.left < frame.left-1 || b.right > frame.right+1 ||
          b.top < frame.top-1 || b.bottom > frame.bottom+1) issues.push(id+" 領域外");
      if (b.height < 11) issues.push(id+" 小さい文字");
      for (const [a,name] of seen) {
        if (Math.min(a.right,b.right)-Math.max(a.left,b.left)>1 &&
            Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>2)
          issues.push(id+" と "+name+" 重なり候補");
      }
      seen.push([b,t.textContent.slice(0,32)]);
    }
  }
  return issues;
}"""


def render(files, out, report):
    origin = "http://127.0.0.1"
    site = Path("site").resolve()

    def serve(route):
        target = (site / unquote(urlsplit(route.request.url).path).lstrip("/")).resolve()
        if target.is_dir():
            target = (target / "index.html").resolve()
        if target.is_relative_to(site) and target.is_file():
            route.fulfill(path=target)
        else:
            route.fulfill(status=404, body="Not found")

    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(channel=os.getenv("NOTEBOOK_BROWSER"))
            page = browser.new_page()
            page.route(origin + "/**", serve)
            # Isolated preview only. No changes to the deployed gate or user profile.
            page.add_init_script("""if (location.origin === 'http://127.0.0.1')
                localStorage.setItem('notebook_passphrase_gate_v1','1')""")
            page.on("pageerror", lambda exc: report("WARNING", f"{page.url} {exc}"))
            for file in files:
                page.goto(origin + "/" + file.url, wait_until="load", timeout=45000)
                page.wait_for_selector("article")
                page.evaluate("document.querySelectorAll('article details').forEach(d=>d.open=true)")
                if page.locator("article .arithmatex").count():
                    page.wait_for_function("""() => [...document.querySelectorAll('article .arithmatex')]
                        .every(n => n.querySelector('mjx-container'))""", timeout=20000)
                    if page.locator("article mjx-merror,article [data-mjx-error]").count():
                        report("ERROR", f"{file.src_uri} MathJax エラー")
                page.evaluate("document.fonts.ready")
                for width in (360, 768, 1280):
                    page.set_viewport_size({"width": width, "height": 900})
                    for mode in ("default", "slate"):
                        page.evaluate("m => document.body.dataset.mdColorScheme=m", mode)
                        page.wait_for_timeout(300)
                        issues = page.evaluate(LAYOUT)
                        label = f"{file.src_uri} {width} {mode}"
                        for issue in issues:
                            report("WARNING", f"{label} {issue}")
                        if issues:
                            page.screenshot(path=out / f"{file.src_uri.replace('/', '_')}-{width}-{mode}.png",
                                            full_page=True)
                        for lab in page.locator("article .memory-lab,article .cycle-lab").all():
                            slider = lab.locator("input[type=range]").first
                            if not slider.is_visible():
                                report("ERROR", f"{label} 操作部が非表示")
                                continue
                            slider.press("Home")
                            first = lab.locator("output").first.inner_text()
                            slider.press("End")
                            if first == lab.locator("output").first.inner_text():
                                report("WARNING", f"{label} 両端で出力が同じ")
                            lab.locator("button").first.click(timeout=3000)
                            if not slider.evaluate("e=>e.value===e.defaultValue"):
                                report("WARNING", f"{label} 初期値を確認")
            browser.close()
        except Error as exc:
            report("ERROR", f"画面検査が未完了 {exc}")
