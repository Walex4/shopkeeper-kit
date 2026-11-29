#!/usr/bin/env python3
"""Build the Shopkeeper Kit Claude plugin from the department folders.

The folder layout is the single source of truth. This script copies it into
plugin shape:

  plugin/shopkeeper-kit/              <- committed, so the GitHub marketplace can install it
    .claude-plugin/plugin.json
    agents/<agent-name>.md              <- departments/*/agent.md
    skills/<skill>/SKILL.md             <- start-here/skills/* and departments/*/skills/*
    skills/house-rules/references/      <- house-rules.md, platforms/, CONNECTORS.md
    skills/store-setup/assets/store-template/  <- store-template/
    skills/shop-playbook/references/    <- departments/*/workflow.md and prompts.md
    README.md, CONNECTORS.md, LICENSE

Usage:
  python3 scripts/build_plugin.py          # build plugin/shopkeeper-kit/ and dist/shopkeeper-kit.plugin
  python3 scripts/build_plugin.py --check  # validate only, write nothing
"""
import argparse
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

NAME = "shopkeeper-kit"
REPO = "Walex4/shopkeeper-kit"
VERSION = "0.3.1"
DESCRIPTION = ("Run an online store from inside Claude: six departments (products, storefront, "
               "content, orders, customer desk, running the store) with agents, skills, prompts "
               "and workflows for Shopify, Etsy and WooCommerce.")

ROOT = Path(__file__).resolve().parent.parent
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Things that should never ship in a public kit.
SECRET_PATTERNS = [
    re.compile(r"sk_(live|test)_[A-Za-z0-9]{8,}"),
    re.compile(r"shpat_[A-Fa-f0-9]{16,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"[A-Za-z0-9._%+-]+@(gmail|yahoo|outlook|hotmail|icloud)\.com"),
]


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    block = text[4:end]
    meta = {}
    key = None
    for line in block.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            key = m.group(1)
            meta[key] = m.group(2).strip()
        elif key and line.strip():
            meta[key] = (meta[key] + " " + line.strip()).strip()
    return meta, text


def collect():
    """Return (skills, agents, errors)."""
    errors = []
    skills = {}
    agents = {}
    skill_dirs = sorted((ROOT / "start-here" / "skills").iterdir()) + sorted(
        p for d in sorted((ROOT / "departments").iterdir()) if d.is_dir()
        for p in sorted((d / "skills").iterdir()) if p.is_dir())
    for sd in skill_dirs:
        if not sd.is_dir():
            continue
        sk = sd / "SKILL.md"
        if not sk.exists():
            errors.append(f"{sd.relative_to(ROOT)}: missing SKILL.md")
            continue
        meta, text = frontmatter(sk)
        if not meta:
            errors.append(f"{sk.relative_to(ROOT)}: missing YAML frontmatter")
            continue
        name = meta.get("name", "")
        if name != sd.name:
            errors.append(f"{sk.relative_to(ROOT)}: name '{name}' != folder '{sd.name}'")
        if not KEBAB.match(name):
            errors.append(f"{sk.relative_to(ROOT)}: name '{name}' is not kebab-case")
        desc = meta.get("description", "").lstrip(">").strip()
        if len(desc) < 40:
            errors.append(f"{sk.relative_to(ROOT)}: description too short")
        if name in skills:
            errors.append(f"duplicate skill name '{name}'")
        words = len(text.split())
        if words > 3000:
            errors.append(f"{sk.relative_to(ROOT)}: {words} words (keep under 3000)")
        skills[name] = sd
    for d in sorted((ROOT / "departments").iterdir()):
        if not d.is_dir():
            continue
        for required in ("agent.md", "prompts.md", "workflow.md", "skills"):
            if not (d / required).exists():
                errors.append(f"{d.relative_to(ROOT)}: missing {required}")
        ag = d / "agent.md"
        if ag.exists():
            meta, _ = frontmatter(ag)
            if not meta:
                errors.append(f"{ag.relative_to(ROOT)}: missing frontmatter")
                continue
            for field in ("name", "description", "model", "color"):
                if not meta.get(field):
                    errors.append(f"{ag.relative_to(ROOT)}: missing '{field}'")
            name = meta.get("name", "")
            if not KEBAB.match(name) or not (3 <= len(name) <= 50):
                errors.append(f"{ag.relative_to(ROOT)}: bad agent name '{name}'")
            if "<example>" not in ag.read_text(encoding="utf-8"):
                errors.append(f"{ag.relative_to(ROOT)}: description needs <example> blocks")
            agents[name] = (d, ag)
    # secret scan across the whole kit
    for f in ROOT.rglob("*"):
        if f.is_file() and "dist" not in f.parts and "plugin" not in f.parts and ".git" not in f.parts and f.suffix in {".md", ".py", ".json", ".csv", ".txt"}:
            body = f.read_text(encoding="utf-8", errors="ignore")
            for pat in SECRET_PATTERNS:
                if pat.search(body):
                    errors.append(f"{f.relative_to(ROOT)}: looks like it contains a secret or personal email ({pat.pattern[:20]}...)")
    return skills, agents, errors


def build(skills, agents):
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    out = ROOT / "plugin" / NAME
    if out.exists():
        shutil.rmtree(out)
    (out / ".claude-plugin").mkdir(parents=True)
    manifest = {
        "name": NAME,
        "version": VERSION,
        "description": DESCRIPTION,
        "author": {"name": "Shopkeeper Kit contributors"},
        "license": "MIT",
        "homepage": f"https://github.com/{REPO}",
        "repository": f"https://github.com/{REPO}",
        "keywords": ["ecommerce", "shopify", "etsy", "woocommerce", "dropshipping",
                     "small-business", "store-operations"],
    }
    (out / ".claude-plugin" / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    if (ROOT / "assets" / "icon.png").exists():
        shutil.copy2(ROOT / "assets" / "icon.png", out / ".claude-plugin" / "icon.png")

    for name, sd in skills.items():
        shutil.copytree(sd, out / "skills" / name, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    ref = out / "skills" / "house-rules" / "references"
    ref.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "house-rules.md", ref / "house-rules.md")
    shutil.copy2(ROOT / "CONNECTORS.md", ref / "CONNECTORS.md")
    shutil.copytree(ROOT / "platforms", ref / "platforms")
    shutil.copytree(ROOT / "store-template", out / "skills" / "store-setup" / "assets" / "store-template")
    pref = out / "skills" / "shop-playbook" / "references"
    pref.mkdir(parents=True, exist_ok=True)
    for d in sorted((ROOT / "departments").iterdir()):
        if d.is_dir():
            slug = re.sub(r"^\d+-", "", d.name)
            shutil.copy2(d / "workflow.md", pref / f"{slug}-workflow.md")
            shutil.copy2(d / "prompts.md", pref / f"{slug}-prompts.md")

    (out / "agents").mkdir()
    for name, (_, ag) in agents.items():
        shutil.copy2(ag, out / "agents" / f"{name}.md")

    shutil.copy2(ROOT / "CONNECTORS.md", out / "CONNECTORS.md")
    shutil.copy2(ROOT / "LICENSE", out / "LICENSE")
    readme = f"""# Shopkeeper Kit (plugin)

{DESCRIPTION}

## Install
In Claude Code:

    /plugin install {NAME} --marketplace {REPO}

Or download `{NAME}.plugin` from the repository's releases and install the file in Claude.

## Start
Say **"set up my store"**. The `store-setup` skill creates a `store/` folder in your working folder and fills in your store profile from your connected tools.

Then try **"good morning"** for your first morning brief, or **"what can you do for my store"** for the full map.

## What's inside
- {len(agents)} agents, one per department
- {len(skills)} skills: {', '.join(sorted(skills))}
- Workflows and prompts in `skills/shop-playbook/references/`
- House rules and platform notes in `skills/house-rules/references/`

Every skill follows the house rules: Claude doesn't type passwords or codes, pay or refund, and it asks before changing prices, discounts, the live storefront or anything public. The rules are instructions, so also give each connector only the access you're comfortable with.

License: MIT. Version {VERSION}.
"""
    (out / "README.md").write_text(readme, encoding="utf-8")

    market = {
        "name": NAME,
        "owner": {"name": REPO.split("/")[0]},
        "metadata": {"description": DESCRIPTION, "version": VERSION},
        "plugins": [{
            "name": NAME,
            "source": f"./plugin/{NAME}",
            "description": DESCRIPTION,
            "version": VERSION,
            "license": "MIT",
            "homepage": f"https://github.com/{REPO}",
            "keywords": manifest["keywords"],
            "category": "productivity",
        }],
    }
    (ROOT / ".claude-plugin").mkdir(exist_ok=True)
    (ROOT / ".claude-plugin" / "marketplace.json").write_text(json.dumps(market, indent=2) + "\n", encoding="utf-8")

    pkg = dist / f"{NAME}.plugin"
    if pkg.exists():
        pkg.unlink()
    with zipfile.ZipFile(pkg, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(out.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(out).as_posix())
    return out, pkg


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build or check the Shopkeeper Kit plugin")
    ap.add_argument("--check", action="store_true", help="validate only")
    a = ap.parse_args(argv)
    skills, agents, errors = collect()
    print(f"skills: {len(skills)}  agents: {len(agents)}")
    if errors:
        print("problems:")
        for e in errors:
            print("  - " + e)
        return 1
    print("structure OK")
    if a.check:
        return 0
    out, pkg = build(skills, agents)
    print(f"built {out.relative_to(ROOT)} and {pkg.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
