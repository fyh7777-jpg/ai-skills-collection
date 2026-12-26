#!/usr/bin/env python3
"""Проверка относительных markdown-ссылок и путей skills/<name>/, scripts/... в корневых доках.

Использование: python3 scripts/check_links.py [файлы...]
По умолчанию проверяет корневые .md + scripts/README.md + docs/*.md.
"""
import os
import re
import sys
from urllib.parse import unquote

ROOT_DOCS = ["README.md", "START_HERE.md", "AGENTS.md", "CLAUDE.md", "SKILL.md",
             "CONTRIBUTING.md", "DEVELOPMENT.md", "WORKFLOWS.md", "CATALOG.md",
             "scripts/README.md", "docs/ROADMAP_3H.md", "docs/submodules.md"]
PLACEHOLDER_SKILLS = {"my-new-skill", "my-skill", "<name>", "<skill-name>", "<kebab-name>", "name"}
LINK_RE = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SKILL_PATH_RE = re.compile(r"`skills/([^/`\s]+)/")
SCRIPT_PATH_RE = re.compile(r"`((?:scripts|docs)/[A-Za-z0-9_./-]+)`")


def check_file(path, root="."):
    problems = []
    text = open(path, encoding="utf-8", errors="replace").read()
    base = os.path.dirname(path)
    for target in LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#", "{")):
            continue
        target = unquote(target.split("#")[0].split("?")[0])
        if not target:
            continue
        if not os.path.exists(os.path.join(base, target)):
            problems.append(f"{path}: битая ссылка -> {target}")
    for name in SKILL_PATH_RE.findall(text):
        if name in PLACEHOLDER_SKILLS:
            continue
        if not os.path.isdir(os.path.join(root, "skills", name)):
            problems.append(f"{path}: нет skills/{name}/")
    for rel in SCRIPT_PATH_RE.findall(text):
        if "<" in rel or ">" in rel:
            continue
        if os.path.basename(rel) in ("test.ts", "run.ts"):  # иллюстративные файлы из шаблона CONTRIBUTING
            continue
        if not os.path.exists(os.path.join(root, rel)):
            problems.append(f"{path}: нет {rel}")
    return problems


def main(argv):
    files = [a for a in argv[1:] if not a.startswith("--")]
    if not files:
        files = [f for f in ROOT_DOCS if os.path.exists(f)]
    problems = []
    for f in files:
        problems.extend(check_file(f))
    for p in problems:
        print("FAIL", p)
    print(f"check_links: {len(files)} файлов, {len(problems)} проблем")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
