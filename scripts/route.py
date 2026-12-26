#!/usr/bin/env python3
"""Роутер навыков: задача (свободный текст) -> топ кандидатов одной строкой каждый.

Смысл: агент не читает каталоги целиком, а запускает
  python3 scripts/route.py "браузерное тестирование страницы"
и открывает только вернувшиеся SKILL.md (progressive disclosure).

Поиск по умолчанию — по топ-левел навыкам; --all включает вложенные SKILL.md.
Вывод компактный; --json для машинного потребления.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate_skill import parse_frontmatter  # noqa: E402

STOP = {
    "the", "a", "an", "and", "or", "for", "to", "of", "in", "on", "with", "use", "using",
    "when", "user", "asks", "ask", "text", "data", "file", "files", "table",
    "нужно", "надо", "сделай", "сделать", "используй", "проверка", "проверьте", "проверить", "проверь",
    "использовать", "задача", "задачу", "хочу", "помоги", "помощь", "про", "для", "по",
}
# Кросс-языковые синонимы: русский запрос -> английские термины описаний (и наоборот).
# Токены-основы: срабатывают и на полные словоформы через префиксное совпадение в _match.
SYNONYM_GROUPS = [
    {"asr", "speech", "audio", "transcription", "transcribe", "аудио", "распозн", "расшифр", "транскрип"},
    {"tts", "озвуч", "synthesis", "synthesize", "озвучка", "голос", "voice"},
    {"xlsx", "excel", "spreadsheet", "таблиц", "csv"},
    {"pdf", "пдф"},
    {"plan", "plans", "planning", "roadmap", "план", "планиров"},
    {"test", "testing", "playwright", "browser", "qa", "тестиров", "браузер", "тест"},
    {"seo", "продвиж", "оптимизац"},
    {"image", "images", "img", "картинк", "фото", "изображен", "рисунок"},
    {"video", "видео", "ролик", "clip"},
    {"ppt", "pptx", "presentation", "презентац", "слайд"},
    {"translate", "translation", "перевод", "переведи"},
    {"email", "mail", "почт", "рассылк"},
    {"security", "secure", "vulnerab", "безопасн", "уязвимост", "audit", "vetting", "scanner", "сканер"},
    {"skill", "skills", "навык", "скилл"},
    {"music", "музык", "song"},
    {"docx", "word", "ворд"},
    {"research", "ресёрч", "тренд", "trends", "trend", "исследован"},
    {"chart", "charts", "diagram", "диаграмм", "график", "визуализ", "visual"},
    {"blog", "article", "стать", "блог", "контент", "writing", "write"},
    {"finance", "stock", "финанс", "акци", "инвестиц", "бирж", "market"},
    {"social", "postiz", "соцсет", "опублик", "publish", "posting", "канал"},
    {"tutor", "репетитор", "обучен", "объясн", "teach", "lesson", "урок"},
    {"reader", "read", "reading", "страниц", "url", "извлеч", "extract"},
    {"methodology", "методолог", "superpower", "tdd"},
    {"debug", "debugging", "отладк", "багфикс"},
    {"vlm", "vision", "зрени", "ocr", "multimodal", "картинк"},
    {"create", "creator", "созда", "новый", "new", "build"},
    {"orchestrator", "orchestration", "мультиагент", "декомпозиц", "координац", "агентный"},
]
TOKEN_RE = re.compile(r"[a-zа-яё0-9]+(?:-[a-z0-9]+)*")


def tokenize(text):
    out = []
    for t in TOKEN_RE.findall(str(text).lower()):
        if "-" in t:  # части дефисных токенов важны сами по себе (веб-страниц → страниц)
            out.extend(p for p in t.split("-") if len(p) >= 3 and p not in STOP)
        if (len(t) >= 3 or t.isdigit()) and t not in STOP:
            out.append(t)
    return out


def _field_tokens(text):
    toks = set()
    for t in tokenize(text):
        toks.add(t)
        toks.update(p for p in t.split("-") if len(p) >= 3)
        toks.update(re.findall(r"[a-zа-яё]+|\d+", t))  # last30days → last/30/days
    return toks


def _common_prefix(a, b):
    n = 0
    for ca, cb in zip(a, b):
        if ca != cb:
            break
        n += 1
    return n


def _match(q, field_tokens):
    if q in field_tokens:
        return True
    # Грубая морфология: совпадение основ = общий префикс ≥6 символов
    # (5 мало: transcription/translate возбудили бы друг друга), плюс
    # короткая полная основа с флексией (план/плана, пункт/пункта).
    for t in field_tokens:
        pref = _common_prefix(q, t)
        if pref >= 6:
            return True
        if pref == min(len(q), len(t)) and pref >= 4 and abs(len(q) - len(t)) <= 3:
            return True
    return False


class Entry:
    __slots__ = ("name", "path", "kind", "description", "name_toks", "trig_toks", "tag_toks", "desc_toks")

    def __init__(self, name, path, kind, meta):
        self.name, self.path, self.kind = name, path, kind
        dv = meta.get("description", "")
        self.description = " ".join(dv) if isinstance(dv, list) else str(dv or "")
        tv = meta.get("trigger", "")
        trigger = ", ".join(str(x) for x in tv) if isinstance(tv, list) else str(tv or "")
        tags = meta.get("tags") if isinstance(meta.get("tags"), list) else []
        self.name_toks = _field_tokens(name)
        self.trig_toks = _field_tokens(trigger)
        self.tag_toks = _field_tokens(" ".join(str(t) for t in tags) + " " + name.replace("-", " "))
        self.desc_toks = _field_tokens(self.description)


def collect_entries(skills_dir="skills", include_nested=False):
    entries = []
    if not os.path.isdir(skills_dir):
        return entries
    for d in sorted(os.listdir(skills_dir)):
        dir_path = os.path.join(skills_dir, d)
        if not os.path.isdir(dir_path):
            continue
        top = os.path.join(dir_path, "SKILL.md")
        if os.path.exists(top):
            meta, _ = parse_frontmatter(open(top, encoding="utf-8", errors="replace").read())
            kind = "bundle" if "<!-- generated: bundle-index" in open(top, encoding="utf-8", errors="replace").read() else "leaf"
            entries.append(Entry(d, f"skills/{d}/SKILL.md", kind, meta))
        if include_nested:
            for root, dirs, files in os.walk(dir_path):
                dirs.sort()
                if "SKILL.md" in files:
                    rel = os.path.relpath(os.path.join(root, "SKILL.md"), skills_dir).replace(os.sep, "/")
                    if rel == f"{d}/SKILL.md":
                        continue
                    meta, _ = parse_frontmatter(open(os.path.join(root, "SKILL.md"), encoding="utf-8", errors="replace").read())
                    nm = str(meta.get("name") or os.path.basename(root))
                    entries.append(Entry(nm, f"skills/{rel}", "nested", meta))
    return entries


def score_entry(entry, qtokens, qphrase, original_tokens=()):
    score = 0
    if qphrase and qphrase in entry.name:
        score += 25
    # Оригинальные токены запроса считаются дважды: точное слово пользователя
    # весомее синонима из расширения (pptx ≠ ppt).
    trig_w = 3 if entry.kind == "bundle" else 6  # у бандла в trigger — чужие вложенные имена
    desc_w = 2 if entry.kind == "bundle" else 3
    for q in list(qtokens) + list(original_tokens):
        if _match(q, entry.name_toks):
            score += 2 if q in ("skill", "skills") else 12  # «skill» в именах — шум
        if _match(q, entry.trig_toks):
            score += trig_w
        if _match(q, entry.tag_toks):
            score += 5
        if _match(q, entry.desc_toks):
            score += desc_w
    return score


def expand_synonyms(qtokens):
    out = list(qtokens)
    for group in SYNONYM_GROUPS:
        hit = any(_match(t, group) for t in qtokens)
        if hit:
            for g in group:
                if g not in out:
                    out.append(g)
    return out


def route(query, skills_dir="skills", include_nested=False, limit=5):
    original = tokenize(query)
    qtokens = expand_synonyms(original)
    qphrase = " ".join(query.lower().split())
    scored = []
    for e in collect_entries(skills_dir, include_nested):
        s = score_entry(e, qtokens, qphrase, original)
        if s > 0:
            scored.append((s, e))
    scored.sort(key=lambda x: (-x[0], x[1].path))
    return scored[:limit]


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    limit = 5
    for a in argv[1:]:
        if a.startswith("--limit="):
            limit = int(a.split("=", 1)[1])
    as_json = "--json" in argv
    include_nested = "--all" in argv
    query = " ".join(args).strip()
    if not query:
        print("usage: route.py \"<задача>\" [--limit=N] [--all] [--json]", file=sys.stderr)
        return 2
    results = route(query, include_nested=include_nested, limit=limit)
    if as_json:
        print(json.dumps(
            [{"score": s, "name": e.name, "kind": e.kind, "path": e.path,
              "description": " ".join(e.description.split())[:200]} for s, e in results],
            ensure_ascii=False, indent=2))
        return 0
    if not results:
        print("Ничего не нашлось. Попробуй другие слова или открой CATALOG.md.")
        return 0
    for i, (s, e) in enumerate(results, 1):
        desc = " ".join(e.description.split())
        if len(desc) > 140:
            desc = desc[:137].rsplit(" ", 1)[0] + "…"
        print(f"{i}. skills/{e.path[len('skills/'):]} — {e.name} ({e.kind}) — {desc}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
