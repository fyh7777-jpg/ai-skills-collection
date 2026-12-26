#!/usr/bin/env python3
"""Идемпотентная доработка топ-левел навыков до MUST из CONTRIBUTING.md.

Что делает (контент тел не переписывает, только добавляет недостающее):
  - frontmatter: name == папка, description (≤1024, с «когда использовать»),
    version (SemVer), tags, trigger, tools — недостающие добавляет, чужие поля
    сохраняет как есть;
  - тело: добавляет отсутствующие разделы «Как использовать / Пример /
    Ограничения / Ключевые файлы» с пометкой <!-- auto-stub --> (честная
    заготовка для ручного обогащения, а не выдуманное содержание);
  - бандлы без SKILL.md: генерирует индексную обёртку со списком вложенных
    навыков (пометка <!-- generated: bundle-index -->);
  - сабмодули из .gitmodules пропускает.

Использование:
  python3 scripts/fix_skills.py [--dry-run] [skills_dir]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate_skill import parse_frontmatter, _submodule_paths  # noqa: E402

STUB = "<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->\n"
FM_RE = re.compile(r"^---\n(.*?)\n---\n?", re.S)
KEY_RE = re.compile(r"^([A-Za-z0-9_-]+):")
XML_TAG = re.compile(r"</?[a-zA-Z][^>\n]*>")


def wrap_text(text, width=76, indent="  "):
    out, line = [], ""
    for word in text.split():
        if line and len(line) + 1 + len(word) > width:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    if line:
        out.append(line)
    return [indent + l for l in out]


def emit_scalar(key, value):
    value = " ".join(str(value).split())
    if len(value) <= 100 and ":" not in value and not value.startswith(("[", "{", ">", "|", '"', "'")):
        return [f"{key}: {value}"]
    return [f"{key}: >"] + wrap_text(value)


def emit_list(key, items):
    clean = []
    for it in items:
        s = re.sub(r"[^A-Za-z0-9_\-./]+", "-", str(it).strip()).strip("-")
        if s and s not in clean:
            clean.append(s)
    return [f"{key}: [{', '.join(clean)}]"]


def split_blocks(fm_text):
    """Топ-левел блоки frontmatter: [(key|None, [строки])] — сырьё сохраняется."""
    blocks, cur_key, cur = [], None, []
    for line in fm_text.split("\n"):
        km = KEY_RE.match(line) if line and not line[0].isspace() else None
        if km:
            if cur or cur_key:
                blocks.append((cur_key, cur))
            cur_key, cur = km.group(1), [line]
        else:
            cur.append(line)
    if cur or cur_key:
        blocks.append((cur_key, cur))
    return blocks


def humanize(name):
    return name.replace("-", " ")


def derive_description(name, body):
    lines = []
    in_fence = False
    for raw in body.splitlines():
        s = raw.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not s or s.startswith(("#", "|", "-", ">", "<", "!")):
            continue
        lines.append(s)
        if len(" ".join(lines)) > 200:
            break
    desc = " ".join(lines).strip()
    if not desc:
        desc = f"{humanize(name)} skill."
    return desc[:280].rsplit(" ", 1)[0] if len(desc) > 280 else desc


def with_when_clause(desc, name):
    if re.search(r"use when|whenever|when (the )?user|when users|используй|когда|применим|use this skill|"
                 r"для задач|primary choice|should be used|use for|запускай|активируй", desc, re.I):
        return desc
    if desc and desc[-1] not in ".!?":
        desc += "."
    tokens = ", ".join(name.split("-"))
    if re.search(r"[а-яА-ЯёЁ]", desc):
        suffix = f" Используй, когда пользователь просит задачу про {humanize(name)} или упоминает {tokens}."
    else:
        suffix = f" Use when the user asks for {humanize(name)} or mentions {tokens}."
    if len(desc) + len(suffix) > 1024:
        desc = desc[: 1024 - len(suffix)].rsplit(" ", 1)[0]
    return desc + suffix


def derive_trigger(name, desc):
    items = [name] + name.split("-")
    items += re.findall(r"`([^`]{2,40})`", desc)
    seen, out = set(), []
    for it in items:
        s = str(it).strip().lower()
        if s and s not in seen:
            seen.add(s)
            out.append(s)
    return ", ".join(out[:10])


def normalize_version(v):
    s = str(v or "").strip()
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", s)
    if m:
        return s
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", s)
    if m:
        return m.group(0)
    m = re.fullmatch(r"(\d+)(?:\.(\d+))?(?:\.(\d+))?", s)
    if m:
        return f"{m.group(1)}.{m.group(2) or 0}.{m.group(3) or 0}"
    return "1.0.0"


def ensure_sections(name, body, extra_files):
    add = []
    if "## Как использовать" not in body:
        add.append(
            "## Как использовать\n\n" + STUB +
            "```\nИспользуй " + name + ".\n[Опиши задачу и входные данные здесь.]\n```\n"
        )
    if "Пример" not in body and "Example" not in body:
        add.append(
            "## Пример\n\n" + STUB +
            "### Вход\n```\nИспользуй " + name + ".\nРеши задачу в области «" + humanize(name) + "» по запросу ниже.\n```\n\n"
            "### Выход\nРезультат строго по назначению выше; перед сдачей — проверка по критериям из раздела «Ограничения».\n"
        )
    if "## Ограничения" not in body and "## Boundaries" not in body:
        add.append(
            "## Ограничения\n\n" + STUB +
            "- Работай только внутри назначения выше; задачи вне области — назови и предложи профильный навык (см. `CATALOG.md`), не делай молча.\n"
            "- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».\n"
            "- Перед завершением сверь результат с запросом и покажи доказательства проверки.\n"
        )
    if "## Ключевые файлы" not in body:
        rows = [f"| `SKILL.md` | Основная инструкция (этот файл) |"]
        for rel, purpose in extra_files:
            rows.append(f"| `{rel}` | {purpose} |")
        add.append("## Ключевые файлы\n\n| Файл | Назначение |\n|------|-----------|\n" + "\n".join(rows) + "\n")
    if add:
        return body.rstrip() + "\n\n" + "\n".join(add)
    return body


def fix_leaf(name, text, dir_path):
    """Вернуть (новый_текст, список_изменений)."""
    if "<!-- generated: bundle-index" in text:  # обёртка бандла — полностью генерируема
        new_text = make_wrapper(name, dir_path)
        return new_text, (["bundle-index перегенерирован"] if new_text != text else [])
    changes = []
    m = FM_RE.match(text.replace("\r\n", "\n"))
    if m:
        fm_text, body = m.group(1), text[m.end():]
        blocks = split_blocks(fm_text)
        meta, _ = parse_frontmatter(text)
    else:
        body, blocks = text, []
        meta = {}
        changes.append("frontmatter добавлен")
    desc_raw = meta.get("description", "")
    desc = " ".join(desc_raw) if isinstance(desc_raw, list) else str(desc_raw or "")
    desc = " ".join(XML_TAG.sub("", desc).split())
    if not desc:
        desc = derive_description(name, body)
        if "frontmatter добавлен" not in changes:
            changes.append("description выведен из тела")
    if len(desc) > 1024:
        desc = desc[:1000].rsplit(" ", 1)[0]
        changes.append("description усечён до ≤1024")
    new_desc = with_when_clause(desc, name)
    if new_desc != desc:
        changes.append("description: добавлен клаузу «когда использовать»")

    repl = {}
    if str(meta.get("name", "")) != name:
        repl["name"] = emit_scalar("name", name)
        if meta.get("name"):
            changes.append(f"name {meta.get('name')!r} → {name!r}")
    if new_desc != str(desc_raw):
        repl["description"] = emit_scalar("description", new_desc)
    nv = normalize_version(meta.get("version"))
    if str(meta.get("version", "")) != nv:
        repl["version"] = emit_scalar("version", nv)
        changes.append("version → SemVer")
    tags = meta.get("tags")
    if not isinstance(tags, list) or not tags:
        new_tags = ([t for t in name.split("-")][:3] + ["ai-skill"])
        repl["tags"] = emit_list("tags", new_tags)
        changes.append("tags добавлены")
    trig = meta.get("trigger")
    if not isinstance(trig, str) or not trig.strip():
        trig_list = meta.get("trigger") if isinstance(trig, list) else []
        tval = ", ".join(str(x) for x in trig_list) if trig_list else derive_trigger(name, new_desc)
        repl["trigger"] = emit_scalar("trigger", tval)
        changes.append("trigger добавлен")
    if "tools" not in meta:
        repl["tools"] = ["tools: []"]
        changes.append("tools добавлен")

    out_lines, seen = [], set()
    for key, lines in blocks:
        if key is None:
            out_lines.extend(lines)
            continue
        seen.add(key)
        if key in repl:
            out_lines.extend(repl[key])
        else:
            cleaned = [XML_TAG.sub("", l) if re.search(r"<[a-zA-Z]", l) else l for l in lines]
            if cleaned != lines:
                changes.append(f"XML-теги вычищены из поля {key}")
            out_lines.extend(cleaned)
    for key in ("name", "description", "version", "tags", "trigger", "tools"):
        if key in repl and key not in seen:
            out_lines.extend(repl[key])
    if not blocks:  # frontmatter не было — собираем канонический
        out_lines = (
            emit_scalar("name", name) + emit_scalar("description", new_desc)
            + emit_scalar("version", nv) + emit_list("tags", [t for t in name.split("-")][:3] + ["ai-skill"])
            + emit_scalar("trigger", derive_trigger(name, new_desc)) + ["tools: []"]
        )

    extra = []
    if os.path.isdir(os.path.join(dir_path, "scripts")):
        extra.append(("scripts/", "Скрипты автоматизации"))
    if os.path.isdir(os.path.join(dir_path, "references")):
        extra.append(("references/", "Справочные материалы (по требованию)"))
    if os.path.isdir(os.path.join(dir_path, "assets")):
        extra.append(("assets/", "Ресурсы и шаблоны"))
    if os.path.exists(os.path.join(dir_path, "README.md")):
        extra.append(("README.md", "Описание пакета"))
    new_body = ensure_sections(name, body, extra)
    if new_body != body:
        changes.append("добавлены недостающие разделы тела")
    new_text = "---\n" + "\n".join(out_lines).strip("\n") + "\n---\n" + new_body
    return new_text, changes


def make_wrapper(name, dir_path):
    nested = []
    for root, dirs, files in os.walk(dir_path):
        dirs.sort()
        if "SKILL.md" in files:
            rel = os.path.relpath(os.path.join(root, "SKILL.md"), dir_path)
            if rel != "SKILL.md":  # не самоперегенерируемся
                nested.append(rel)
    nested.sort()
    rows, names = [], []
    for rel in nested:
        nm = os.path.basename(os.path.dirname(rel)) or name
        names.append(nm)
        desc = ""
        try:
            meta, _ = parse_frontmatter(open(os.path.join(dir_path, rel), encoding="utf-8", errors="replace").read())
            d = meta.get("description", "")
            desc = " ".join(d).split() if isinstance(d, list) else str(d or "").split()
            desc = " ".join(desc)[:110].replace("|", "\\|")
        except Exception:
            pass
        rows.append(f"| `{nm}` | `{rel}` | {desc} |")
    roots = [f for f in ("README.md", "AGENTS.md", "CLAUDE.md") if os.path.exists(os.path.join(dir_path, f))]
    listed = ", ".join(names[:6]) + ("…" if len(names) > 6 else "")
    desc = (f"Bundle index: {len(names)} nested skills ({listed}). Use when the user needs one of "
            f"these skills or mentions {humanize(name)}: open exactly one nested SKILL.md from the table below.")
    if 0 < len(names) <= 3:  # малому бандлу описание даёт роутеру семантику, а не только имена
        snippets = []
        for rel in nested:
            try:
                meta, _ = parse_frontmatter(open(os.path.join(dir_path, rel), encoding="utf-8", errors="replace").read())
                dv = meta.get("description", "")
                s = " ".join(" ".join(dv) if isinstance(dv, list) else str(dv or "").split())
                if s:
                    snippets.append(f"{os.path.basename(os.path.dirname(rel))}: " + s[:160].rsplit(" ", 1)[0])
            except Exception:
                pass
        if snippets:
            cand = (f"Bundle of {len(names)} nested skills. " + " ".join(snippets)
                    + f" Use when user needs {humanize(name)}: open exactly one nested SKILL.md below.")
            if len(cand) <= 1024:
                desc = cand
    trig = ", ".join(dict.fromkeys([name] + names[:9]))
    fm = (
        emit_scalar("name", name) + emit_scalar("description", desc[:1024])
        + emit_scalar("version", "1.0.0") + emit_list("tags", ["bundle"] + name.split("-")[:2])
        + emit_scalar("trigger", trig) + ["tools: []"]
    )
    entry = "\n".join(f"- `{r}` — точка входа пакета ({r.rsplit('/',1)[0] or '.'})" for r in roots)
    body = (
        "\n<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; "
        "пересоздаётся из вложенных SKILL.md -->\n\n"
        f"# {name} — индекс бандла\n\n"
        f"Это **не один навык**, а пакет из {len(names)} вложенных навыков. По принципу progressive "
        "disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.\n\n"
        "## Как использовать\n\n```\nИспользуй " + name + ".\n[Задача; нужен вложенный навык: " + (names[0] if names else "—") + "]\n```\n\n"
        "## Пример\n\n### Вход\n```\nИспользуй " + name + ".\nНужно: " + (names[0] if names else "вложенный навык") + ".\n```\n\n"
        "### Выход\nОткрыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.\n\n"
        + (f"## Точки входа пакета\n\n{entry}\n\n" if entry else "")
        + "## Вложенные навыки\n\n| Навык | Путь | Что делает |\n|-------|------|------------|\n"
        + "\n".join(rows) + "\n\n"
        "## Ограничения\n\n"
        "- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.\n"
        "- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.\n\n"
        "## Ключевые файлы\n\n| Файл | Назначение |\n|------|-----------|\n"
        "| `SKILL.md` | Этот индекс бандла |\n"
        + "\n".join(f"| `{r}` | Вложенный навык |" for r in nested[:65])
        + ("\n| … | … | (полный список — в таблице «Вложенные навыки» выше) |" if len(nested) > 65 else "")
        + "\n"
    )
    return "---\n" + "\n".join(fm) + "\n---\n" + body


def main(argv):
    dry = "--dry-run" in argv
    if "--nested" in argv:  # пилот: доработка вложенных навыков одного бандла
        bundle = argv[argv.index("--nested") + 1]
        changed = []
        for root, dirs, files in os.walk(bundle):
            dirs.sort()
            if "SKILL.md" not in files or os.path.abspath(root) == os.path.abspath(bundle):
                continue
            md_path = os.path.join(root, "SKILL.md")
            if os.path.islink(md_path):
                continue  # симлинк на топовый SKILL.md: правится только целевой файл
            text = open(md_path, encoding="utf-8", errors="replace").read()
            new_text, changes = fix_leaf(os.path.basename(root), text, root)
            if new_text != text:
                print(f"FIX-NESTED {md_path}: {'; '.join(changes) if changes else 'обновлён'}")
                changed.append(md_path)
                if not dry:
                    open(md_path, "w", encoding="utf-8").write(new_text)
        print(f"{'dry-run: ' if dry else ''}nested в {bundle}: изменено {len(changed)}")
        return 0
    args = [a for a in argv[1:] if not a.startswith("--")]
    skills_dir = args[0] if args else "skills"
    root = os.path.dirname(os.path.abspath(skills_dir))
    skip = {os.path.basename(p.rstrip("/")) for p in _submodule_paths(root)}
    changed, skipped = [], []
    for d in sorted(os.listdir(skills_dir)):
        dir_path = os.path.join(skills_dir, d)
        if not os.path.isdir(dir_path):
            continue
        if d in skip:
            skipped.append(d)
            continue
        md_path = os.path.join(dir_path, "SKILL.md")
        if not os.path.exists(md_path):
            new_text = make_wrapper(d, dir_path)
            print(f"WRAPPER {d}: сгенерирован индекс бандла")
            changed.append(d)
            if not dry:
                open(md_path, "w", encoding="utf-8").write(new_text)
            continue
        text = open(md_path, encoding="utf-8", errors="replace").read()
        new_text, changes = fix_leaf(d, text, dir_path)
        if new_text != text:
            print(f"FIX {d}: {'; '.join(changes) if changes else 'frontmatter/разделы'}")
            changed.append(d)
            if not dry:
                open(md_path, "w", encoding="utf-8").write(new_text)
    print(f"{'dry-run: ' if dry else ''}изменено: {len(changed)}, пропущены сабмодули: {', '.join(skipped) or '—'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
