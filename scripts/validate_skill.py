#!/usr/bin/env python3
"""Валидатор SKILL.md: agentskills.io spec + MUST-правила этого репозитория.

Без внешних зависимостей (PyYAML не нужен): frontmatter парсится мини-парсером,
который понимает скаляры, block scalars (>, |), inline-списки и вложенные карты
(игнорирует их содержимое, сохраняя только ключи верхнего уровня).

Использование:
  python3 scripts/validate_skill.py skills/my-skill/     # один навык
  python3 scripts/validate_skill.py --all [skills_dir]   # все топ-левел навыки
"""
import os
import re
import sys

_KEY_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")
_SECRET_VALUE = re.compile(
    r"(?i)\b(api[_-]?key|secret[_-]?key|access[_-]?token|auth[_-]?token|token|password|passwd|private[_-]?key)\b"
    r"\s*[:=]\s*['\"](?!YOUR_|REPLACE_|<|example|placeholder|xxx|fake|test|dummy|password|changeme)[A-Za-z0-9_\-\.]{8,}['\"]"
)
_SECRET_PREFIX = re.compile(r"\b(ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,})\b")
PLACEHOLDER = re.compile(r"YOUR_|REPLACE_|<your|example|placeholder|PLACEHOLDER", re.I)


def _strip_quotes(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        inner = v[1:-1]
        if v[0] == '"':
            inner = inner.replace('\\"', '"').replace("\\n", "\n")
        else:
            inner = inner.replace("''", "'")
        return inner.strip()
    return v


def _parse_inline_list(v):
    inner = v.strip()[1:-1].strip()
    if not inner:
        return []
    parts, buf, quote = [], "", None
    for ch in inner:
        if quote:
            buf += ch
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            buf += ch
        elif ch == ",":
            parts.append(buf.strip())
            buf = ""
        else:
            buf += ch
    if buf.strip():
        parts.append(buf.strip())
    return [_strip_quotes(p) for p in parts if p.strip()]


def parse_frontmatter(md):
    """Вернуть (meta: dict, body: str). meta={} если frontmatter нет/не распарсился."""
    text = md.replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)(\n---|\n\.\.\.)\n?", text, re.S)
    if not m:
        return {}, md
    fm, body = m.group(1), text[m.end():]
    lines = fm.split("\n")
    meta = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        km = _KEY_RE.match(line) if line and not line[0].isspace() else None
        if not km:
            i += 1
            continue
        key, val = km.group(1), km.group(2).strip()
        i += 1
        if val in (">", ">-", ">+", "|", "|-", "|+"):
            parts = []
            while i < len(lines) and (lines[i].strip() == "" or lines[i][0].isspace()):
                parts.append(lines[i].strip())
                i += 1
            meta[key] = " ".join(p for p in parts if p).strip()
        elif val == "":
            # блок-список или вложенная карта — собираем только список
            items, nested = [], False
            j = i
            while j < len(lines) and (lines[j].strip() == "" or lines[j][0].isspace()):
                s = lines[j].strip()
                if s.startswith("- "):
                    items.append(_strip_quotes(s[2:].strip()))
                elif s:
                    nested = True
                j += 1
            meta[key] = items if items else {}
            if not items:
                i = j
            else:
                i = j
        elif val.startswith("[") and val.endswith("]"):
            meta[key] = _parse_inline_list(val)
        else:
            parts = [_strip_quotes(val)]
            # продолжения обычной (не-блочной) строки: отступ + не ключ
            while i < len(lines) and lines[i].strip() and lines[i][0].isspace() \
                    and not _KEY_RE.match(lines[i].strip()):
                parts.append(lines[i].strip())
                i += 1
            meta[key] = " ".join(parts).strip()
    return meta, body


def validate_skill(md, dir_name, all_names=None):
    res = []
    fail = lambda c, m: res.append(("FAIL", c, m))
    warn = lambda c, m: res.append(("WARN", c, m))
    text = md.replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        fail("E_FM", "нет YAML frontmatter")
        return res
    fm, body = m.group(1), text[m.end():]
    if re.search(r"<[a-zA-Z]+", fm):
        fail("E_XML", "XML в frontmatter (AST10)")
    meta, _ = parse_frontmatter(text)
    if not meta:
        fail("E_FM", "frontmatter не парсится")
        return res
    name = str(meta.get("name", ""))
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        fail("E_NAME", f"name не по spec: {name!r}")
    elif name != dir_name:
        fail("E_NAME", f"name {name!r} != папка {dir_name!r}")
    if all_names and all_names.count(name) > 1:
        fail("E_DUP", f"name не уникален: {name}")
    desc = str(meta.get("description", "") or "").strip()
    desc = desc if isinstance(desc, str) else str(desc)
    dmeta = meta.get("description", "")
    desc = " ".join(dmeta) if isinstance(dmeta, list) else str(dmeta or "").strip()
    if not 1 <= len(desc) <= 1024:
        fail("E_DESC", f"description {len(desc)} симв (нужно 1..1024)")
    elif not re.search(r"use when|используй|когда|применим|для задач|use for|lowest|when the user", desc, re.I):
        warn("W_DESC_WHEN", "description без «когда использовать» (спека: what + when)")
    if not str(meta.get("trigger", "") or "").strip():
        fail("E_TRIGGER", "нет trigger (MUST)")
    if "## Ограничения" not in body and "## Boundaries" not in body:
        fail("E_BOUNDS", "нет ограничений (MUST)")
    if "Пример" not in body and "Example" not in body:
        fail("E_EXAMPLE", "нет примера (MUST)")
    for pat in (_SECRET_VALUE, _SECRET_PREFIX):
        hit = None
        for ln in text.splitlines():
            if pat.search(ln) and not PLACEHOLDER.search(ln):
                hit = ln.strip()[:80]
                break
        if hit:
            fail("E_SECRET", f"возможный секрет: {hit}")
            break
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(meta.get("version", ""))):
        warn("W_VERSION", "version не SemVer")
    if not isinstance(meta.get("tags"), list) or not meta.get("tags"):
        warn("W_TAGS", "нет tags")
    if "tools" not in meta:
        warn("W_TOOLS", "нет tools")
    if "## Как использовать" not in body:
        warn("W_USAGE", "нет 'Как использовать'")
    if len(text.splitlines()) >= 500:
        warn("W_LINES", "тело >=500 строк (спека рекомендует <500)")
    return res


def _submodule_paths(root):
    gm = os.path.join(root, ".gitmodules")
    paths = set()
    if os.path.exists(gm):
        for line in open(gm, encoding="utf-8", errors="replace"):
            line = line.strip()
            if line.startswith("path"):
                paths.add(line.split("=", 1)[-1].strip())
    return paths


def validate_all(skills_dir, root="."):
    """Проверить все skills/*/SKILL.md. Вернуть (results, skipped_submodules)."""
    skip = {os.path.basename(p.rstrip("/")) for p in _submodule_paths(root)}
    results, skipped = [], []
    if not os.path.isdir(skills_dir):
        return results, skipped
    names = []
    entries = []
    for d in sorted(os.listdir(skills_dir)):
        full = os.path.join(skills_dir, d)
        if not os.path.isdir(full):
            continue
        md_path = os.path.join(full, "SKILL.md")
        if not os.path.exists(md_path):
            if d in skip:
                skipped.append(d)
            else:
                results.append((d, [("FAIL", "E_MISSING", "нет SKILL.md")]))
            continue
        md = open(md_path, encoding="utf-8", errors="replace").read()
        meta, _ = parse_frontmatter(md)
        names.append(str(meta.get("name", "")))
        entries.append((d, md))
    for d, md in entries:
        results.append((d, validate_skill(md, d, names)))
    return results, skipped


def validate_nested(skills_dir):
    """Отчёт по ВСЕМ SKILL.md в дереве (включая вложенные vendor-навыки).

    Возвращает (total, passed, counter_fail, examples). Дубли имён не проверяются:
    в бандлах одного апстрима легитимны повторы. Режим отчётный — exit 0."""
    import collections
    total = passed = 0
    counter = collections.Counter()
    examples = []
    by_top = collections.defaultdict(lambda: [0, 0])  # top -> [total, passed]
    for root, dirs, files in os.walk(skills_dir):
        dirs.sort()
        if "SKILL.md" not in files:
            continue
        md_path = os.path.join(root, "SKILL.md")
        if os.path.islink(md_path):
            continue  # симлинк-алиас топового навыка: валидируется по целевому пути
        dir_name = os.path.basename(root)
        top = os.path.relpath(root, skills_dir).split(os.sep)[0]
        md = open(md_path, encoding="utf-8", errors="replace").read()
        res = validate_skill(md, dir_name)
        fails = [r for r in res if r[0] == "FAIL"]
        total += 1
        by_top[top][0] += 1
        if fails:
            for _l, c, _m in fails:
                counter[c] += 1
            if len(examples) < 15:
                examples.append((md_path, ", ".join(c for _l, c, _m in fails)))
        else:
            passed += 1
            by_top[top][1] += 1
    return total, passed, counter, examples, dict(by_top)


def main(argv):
    if len(argv) > 1 and argv[1] == "--nested-report":
        skills_dir = argv[2] if len(argv) > 2 else "skills"
        total, passed, counter, examples, by_top = validate_nested(skills_dir)
        for path, codes in examples:
            print(f"FAIL {path}: {codes}")
        print(f"nested-report: {passed}/{total} PASS ({passed/total:.0%})" if total else "nested-report: пусто")
        if counter:
            print("коды ошибок:", ", ".join(f"{c}×{n}" for c, n in counter.most_common()))
        worst = sorted(((p / t, t, p, name) for name, (t, p) in by_top.items() if t >= 5))
        if worst:
            print("худшие бандлы (доля PASS, файлов≥5):")
            for rate, t, p, name in worst[:8]:
                print(f"  {name}: {p}/{t} ({rate:.0%})")
        print("режим отчётный: вложенные vendor-навыки этим гейтом не блокируются")
        return 0
    if len(argv) > 1 and argv[1] == "--all":
        skills_dir = argv[2] if len(argv) > 2 else "skills"
        root = os.path.dirname(os.path.abspath(skills_dir))
        results, skipped = validate_all(skills_dir, root)
        fails = warns = 0
        for d, res in results:
            f = [r for r in res if r[0] == "FAIL"]
            w = [r for r in res if r[0] == "WARN"]
            fails += len(f)
            warns += len(w)
            if f:
                print(f"FAIL {d}: " + "; ".join(f"{c} {m}" for _, c, m in f))
        passed = sum(1 for _, r in results if not any(x[0] == "FAIL" for x in r))
        print(f"--all: {passed}/{len(results)} PASS, {fails} must-fix, {warns} warn"
              + (f"; пропущены сабмодули (без .gitmodules-инициализации): {', '.join(skipped)}" if skipped else ""))
        return 1 if fails else 0
    path = argv[1] if len(argv) > 1 else "."
    md_path = os.path.join(path, "SKILL.md") if os.path.isdir(path) else path
    dir_name = os.path.basename(os.path.dirname(os.path.abspath(md_path)))
    md = open(md_path, encoding="utf-8", errors="replace").read()
    res = validate_skill(md, dir_name)
    for l, c, m in res:
        print(f"{l} {c}: {m}")
    fails = sum(1 for l, _, _ in res if l == "FAIL")
    print(f"{md_path}: {'FAIL' if fails else 'PASS'} ({fails} must-fix, {len(res)-fails} warn)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
