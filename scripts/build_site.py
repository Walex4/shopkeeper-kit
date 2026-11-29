#!/usr/bin/env python3
"""Fill the website's prompts library from departments/*/prompts.md.

The prompts on shopkeeperkit.com are generated, so they always match the kit.
The generated block sits between <!-- prompts:start --> and <!-- prompts:end -->
in site/index.html.

Usage:
  python3 scripts/build_site.py          # rewrite the block in site/index.html
  python3 scripts/build_site.py --check  # exit 1 if site/index.html is out of date
"""
import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site" / "index.html"
START, END = "<!-- prompts:start -->", "<!-- prompts:end -->"


def parse(path):
    text = path.read_text(encoding="utf-8")
    title = re.search(r"^#\s+(.+?):\s*prompts\s*$", text, re.M).group(1).strip()
    prompts = []
    for m in re.finditer(r"^##\s+\d+\.\s+(.+?)\s*\n+>\s*(.+?)\s*$", text, re.M):
        prompts.append((m.group(1).strip(), m.group(2).strip()))
    if len(prompts) != 4:
        raise SystemExit(f"{path.relative_to(ROOT)}: expected 4 prompts, found {len(prompts)}")
    return title, prompts


def mark_brackets(s):
    s = html.escape(s, quote=False)
    return re.sub(r"\[([^\]]+)\]", r"<mark>[\1]</mark>", s)


def render():
    depts = [parse(p) for p in sorted((ROOT / "departments").glob("*/prompts.md"))]
    out = ['<div class="pl" data-tabs>', '  <div class="tabs" role="tablist" aria-label="Departments">']
    for i, (title, _) in enumerate(depts, 1):
        sel = "true" if i == 1 else "false"
        out.append(f'    <button type="button" role="tab" id="pl-tab-{i}" aria-controls="pl-{i}" aria-selected="{sel}">{html.escape(title)}</button>')
    out.append("  </div>")
    n = 0
    for i, (title, prompts) in enumerate(depts, 1):
        out.append(f'  <div class="panel" role="tabpanel" id="pl-{i}" aria-labelledby="pl-tab-{i}">')
        out.append(f'    <h3 class="panel-title">{html.escape(title)}</h3>')
        out.append('    <div class="prompts">')
        for name, text in prompts:
            n += 1
            out.append('      <article class="prompt">')
            out.append(f'        <h4>{html.escape(name)}</h4>')
            out.append(f'        <p id="p{n}">{mark_brackets(text)}</p>')
            out.append(f'        <button type="button" class="copy" data-copy-target="p{n}" aria-label="Copy the prompt: {html.escape(name)}">Copy</button>')
            out.append("      </article>")
        out.append("    </div>")
        out.append("  </div>")
    out.append("</div>")
    return "\n".join(out), n


def main(argv=None):
    ap = argparse.ArgumentParser(description="Fill the website's prompts library")
    ap.add_argument("--check", action="store_true", help="only check that site/index.html is up to date")
    a = ap.parse_args(argv)
    page = SITE.read_text(encoding="utf-8")
    if START not in page or END not in page:
        raise SystemExit("site/index.html is missing the prompts markers")
    block, n = render()
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), START + "\n" + block + "\n" + END, page, flags=re.S)
    if a.check:
        if new != page:
            print("site/index.html prompts are out of date: run python3 scripts/build_site.py")
            return 1
        print(f"site prompts OK ({n} prompts)")
        return 0
    SITE.write_text(new, encoding="utf-8")
    print(f"wrote {n} prompts into site/index.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
