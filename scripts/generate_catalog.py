#!/usr/bin/env python3
"""Генератор catalog.json + CATALOG.md из файловой системы (единый источник правды).

Категории берутся из карты в DEVELOPMENT.md + FALLBACK_CATEGORIES ниже.
Не редактируйте catalog.json/CATALOG.md руками — правьте навыки и перегенерируйте:

  python3 scripts/generate_catalog.py           # перезаписать
  python3 scripts/generate_catalog.py --check   # только проверить свежесть (для CI)
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate_skill import parse_frontmatter, _submodule_paths  # noqa: E402

CATEGORY_ORDER = [
    ("coding", "Кодирование и разработка"),
    ("research", "Исследование и анализ"),
    ("quality", "Качество и безопасность"),
    ("pm", "PM и стратегия"),
    ("content", "Контент и письмо"),
    ("documents", "Документы и визуализация"),
    ("marketing", "Маркетинг и коммуникация"),
    ("media", "Медиа и генерация"),
    ("meta", "Meta-навыки"),
    ("infrastructure", "Инфраструктура и интеграции"),
]
_HEADING_MAP = [
    ("КОДИРОВАНИЕ", "coding"), ("ИССЛЕДОВАНИЕ", "research"), ("КАЧЕСТВО", "quality"),
    ("PM И СТРАТЕГИЯ", "pm"), ("КОНТЕНТ", "content"), ("ДОКУМЕНТЫ", "documents"),
    ("МАРКЕТИНГ", "marketing"), ("МЕДИА", "media"), ("META", "meta"),
]
# Классификация навыков, отсутствующих в карте DEVELOPMENT.md (по именам/описаниям).
FALLBACK_CATEGORIES = {
    "ffmpeg": "media", "imagemagick": "media", "image-gen-edit": "media",
    "image-edit": "media", "image-understand": "media", "video-understand": "media",
    "color": "documents", "pptx": "documents", "nanobanana-ppt": "documents",
    "frontend-slides": "documents", "hand-drawn-diagrams": "documents",
    "memory-edit": "meta", "tasks": "meta", "skill-installer": "meta",
    "mcp": "infrastructure", "onelife-gamedev": "coding", "ekos-rvos": "research",
    "hermes-local-agent": "infrastructure", "ai-ecosystem": "meta",
    "ai-news-collectors": "research", "anti-pua": "meta", "auto-target-tracker": "coding",
    "charlie-cfo": "pm", "contentanalysis": "research", "courier-skills": "marketing",
    "dream-interpreter": "research", "get-fortune-analysis": "research",
    "gift-evaluator": "research", "interview-designer": "pm",
    "market-research-reports": "research", "mindfulness-meditation": "content",
    "multi-search-engine": "research", "podcast-generate": "media",
    "stock-analysis-skill": "research", "storyboard-manager": "content",
    "translate-book": "content", "tweetclaw": "marketing", "vexor": "coding",
    "web-reader": "research", "web-search": "research", "web-shader-extractor": "coding",
    "wonda": "media", "x-article-publisher": "marketing", "youtube-clipper": "media",
    "advertising-skills-kimbarrett": "marketing", "ai-marketing-skills-brian": "marketing",
    "ai-skills-sanjay": "meta", "aminer-academic-search": "research",
    "aminer-daily-paper": "research", "aminer-free-academic": "research",
    "app-store-preflight": "quality", "aso-skills": "marketing",
    "beautiful-prose": "content", "blog-writer": "content", "coding-agent": "coding",
    "creative-director": "coding", "dorothy": "coding", "email-marketing-bible": "marketing",
    "finance": "research", "founder-skills": "pm", "humanize-chinese": "content",
    "humanizer": "content", "linear-skill": "pm", "marketing-mode": "marketing",
    "notebooklm-skill": "research", "openaccountants": "research",
    "platform-design-skills": "coding", "postiz-agent": "marketing", "ppt": "documents",
    "qingyan-research": "research", "rails-upgrade": "coding", "resume-skills": "content",
    "seo-content-writer": "marketing", "skill-finder-cn": "meta",
    "superpowers-lab": "meta", "ui-ux-pro-max": "coding", "unslop": "content",
    "venice-skills": "coding", "whatsapp-skills": "marketing",
    "writing-plans": "coding", "agent-browser": "coding", "browser-use": "infrastructure",
    "mem0": "infrastructure", "mcp-servers": "infrastructure", "agno-framework": "infrastructure",
    "agency-agents": "meta", "asr": "media", "llm": "media", "tts": "media", "vlm": "media",
    "clawmoat": "quality", "grill-lite": "meta",
}


def categories_from_development(root, dir_names):
    path = os.path.join(root, "DEVELOPMENT.md")
    mapping = {}
    if not os.path.exists(path):
        return mapping
    text = open(path, encoding="utf-8", errors="replace").read()
    current = None
    for line in text.splitlines():
        if line.startswith("####"):
            current = None
            for marker, slug in _HEADING_MAP:
                if marker in line.upper():
                    current = slug
                    break
            continue
        if line.startswith("## ") and not line.startswith("####"):
            current = None
            continue
        if current:
            for tok in re.findall(r"`([a-z0-9][a-z0-9-]*)`", line):
                if tok in dir_names and tok not in mapping:
                    mapping[tok] = current
    return mapping


def submodule_map(root):
    """path -> url из .gitmodules."""
    out = {}
    gm = os.path.join(root, ".gitmodules")
    if not os.path.exists(gm):
        return out
    cur_path = None
    for line in open(gm, encoding="utf-8", errors="replace"):
        s = line.strip()
        if s.startswith("path"):
            cur_path = s.split("=", 1)[-1].strip()
        elif s.startswith("url") and cur_path:
            out[cur_path] = s.split("=", 1)[-1].strip()
            cur_path = None
    return out


def count_nested(dir_path):
    n = 0
    for _root, _dirs, files in os.walk(dir_path):
        n += files.count("SKILL.md")
    return n


def build_catalog(root="."):
    skills_dir = os.path.join(root, "skills")
    dir_names = sorted(d for d in os.listdir(skills_dir)
                       if os.path.isdir(os.path.join(skills_dir, d)))
    dir_set = set(dir_names)
    cat_map = categories_from_development(root, dir_set)
    for k, v in FALLBACK_CATEGORIES.items():
        cat_map.setdefault(k, v)
    sub_paths = _submodule_paths(root)
    submodule_names = {os.path.basename(p.rstrip("/")) for p in sub_paths}
    sub_urls = submodule_map(root)

    skills, total_files = [], 0
    for d in dir_names:
        dir_path = os.path.join(skills_dir, d)
        md_path = os.path.join(dir_path, "SKILL.md")
        nested_total = count_nested(dir_path)
        total_files += nested_total
        if d in submodule_names:
            skills.append({
                "name": d, "path": f"skills/{d}", "skill_md": None, "kind": "submodule",
                "category": cat_map.get(d), "description": "Submodule: требуется git submodule update --init -- skills/" + d,
                "trigger": "", "tags": ["submodule"], "nested_count": nested_total,
                "lines": 0, "upstream": sub_urls.get(f"skills/{d}"),
                "init_command": f"git submodule update --init skills/{d}",
            })
            continue
        kind = "leaf"
        desc = trigger = ""
        tags = []
        lines = 0
        if os.path.exists(md_path):
            text = open(md_path, encoding="utf-8", errors="replace").read()
            lines = len(text.splitlines())
            if "<!-- generated: bundle-index" in text:
                kind = "bundle"
            meta, _ = parse_frontmatter(text)
            dv = meta.get("description", "")
            desc = " ".join(dv) if isinstance(dv, list) else str(dv or "")
            tv = meta.get("trigger", "")
            trigger = ", ".join(str(x) for x in tv) if isinstance(tv, list) else str(tv or "")
            tags = meta.get("tags") if isinstance(meta.get("tags"), list) else []
        skills.append({
            "name": d, "path": f"skills/{d}",
            "skill_md": f"skills/{d}/SKILL.md" if os.path.exists(md_path) else None,
            "kind": kind, "category": cat_map.get(d),
            "description": " ".join(desc.split()), "trigger": " ".join(trigger.split()),
            "tags": [str(t) for t in tags], "nested_count": max(nested_total - 1, 0),
            "lines": lines, "upstream": None, "init_command": None,
        })

    counts = {"leaf": 0, "bundle": 0, "submodule": 0,
              "long_body": sum(1 for s in skills if s["lines"] >= 500)}
    cat_counts = {}
    for s in skills:
        counts[s["kind"]] = counts.get(s["kind"], 0) + 1
        if s["category"]:
            cat_counts[s["category"]] = cat_counts.get(s["category"], 0) + 1
    categories = {}
    for slug, title in CATEGORY_ORDER:
        if cat_counts.get(slug):
            categories[slug] = {"name": title, "count": cat_counts[slug]}
    known = sum(1 for s in skills if s["category"])
    catalog = {
        "version": "3.1.0",
        "generated_by": "scripts/generate_catalog.py",
        "standard": "https://agentskills.io/specification",
        "repository": "https://github.com/fyh7777-jpg/ai-skills-collection",
        "total_top_level": len(skills),
        "skill_md_files_total": total_files,
        "counts": counts,
        "classified": known,
        "categories": categories,
        "skills": skills,
    }
    return catalog


def render_catalog_md(catalog):
    lines = [
        "# CATALOG.md — сгенерированный каталог навыков",
        "",
        "<!-- generated by scripts/generate_catalog.py — не редактировать руками. -->",
        "",
        f"Топ-левел: **{catalog['total_top_level']}** (`leaf` {catalog['counts']['leaf']} · "
        f"`bundle` {catalog['counts']['bundle']} · `submodule` {catalog['counts']['submodule']}); "
        f"всего `SKILL.md` в дереве: **{catalog['skill_md_files_total']}**.",
        "",
        "**Токен-правило:** не читай этот файл целиком ради одной задачи — запусти "
        "`python3 scripts/route.py \"<задача>\"` и открой только возвращённые пути.",
        "",
    ]
    by_cat = {}
    for s in catalog["skills"]:
        by_cat.setdefault(s["category"] or "unclassified", []).append(s)
    cat_names = dict(CATEGORY_ORDER)
    for slug in [c for c, _ in CATEGORY_ORDER if c in by_cat] + (["unclassified"] if "unclassified" in by_cat else []):
        items = by_cat[slug]
        lines.append(f"## {cat_names.get(slug, 'Без категории')} ({len(items)})")
        lines.append("")
        for s in items:
            desc = s["description"]
            if len(desc) > 130:
                desc = desc[:127].rsplit(" ", 1)[0] + "…"
            path = f"`{s['skill_md']}`" if s["skill_md"] else f"`{s['path']}` (init: `{s['init_command']}`)"
            extra = f", вложенных: {s['nested_count']}" if s["nested_count"] else ""
            lines.append(f"- `{s['name']}` ({s['kind']}{extra}) — {desc} → {path}")
        lines.append("")
    longs = sorted((s for s in catalog["skills"] if s["lines"] >= 500),
                   key=lambda s: -s["lines"])
    if longs:
        lines.append(f"## Длинные тела (≥500 строк, {len(longs)})")
        lines.append("")
        lines.append("Спека agentskills.io рекомендует <500 строк: кандидаты на вынос справочных разделов в `references/`.")
        lines.append("")
        for s in longs:
            lines.append(f"- `{s['name']}` — {s['lines']} строк → `{s['skill_md']}`")
        lines.append("")
    lines += ["## Перегенерация", "", "```bash", "python3 scripts/generate_catalog.py", "```", ""]
    return "\n".join(lines)


def main(argv):
    check = "--check" in argv
    root = "."
    catalog = build_catalog(root)
    json_text = json.dumps(catalog, ensure_ascii=False, indent=2) + "\n"
    md_text = render_catalog_md(catalog)
    json_path = os.path.join(root, "catalog.json")
    md_path = os.path.join(root, "CATALOG.md")
    if check:
        ok = True
        for path, expected in ((json_path, json_text), (md_path, md_text)):
            actual = open(path, encoding="utf-8").read() if os.path.exists(path) else None
            if actual != expected:
                print(f"STALE: {path} не совпадает с генератором (запусти scripts/generate_catalog.py)")
                ok = False
        unclassified = [s["name"] for s in catalog["skills"] if not s["category"]]
        if unclassified:
            print(f"STALE: без категории: {', '.join(unclassified)} — добавь в FALLBACK_CATEGORIES в generate_catalog.py")
            ok = False
        print("catalog: OK" if ok else "catalog: FAIL")
        return 0 if ok else 1
    open(json_path, "w", encoding="utf-8").write(json_text)
    open(md_path, "w", encoding="utf-8").write(md_text)
    print(f"catalog.json + CATALOG.md: top={catalog['total_top_level']} "
          f"leaf={catalog['counts']['leaf']} bundle={catalog['counts']['bundle']} "
          f"submodule={catalog['counts']['submodule']} files={catalog['skill_md_files_total']} "
          f"classified={catalog['classified']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
