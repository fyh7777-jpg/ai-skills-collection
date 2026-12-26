#!/usr/bin/env python3
"""Токен-аудит входа: авто-загружаемые файлы + START_HERE + один навык.

Оценка токенов грубая (chars/4) — годится для гейтов-регрессий, не для биллинга.
Бюджеты: AGENTS+CLAUDE (авто-загрузка) ≤1500, START_HERE ≤2000,
симуляция первой задачи (авто + START + grill-lite) ≤6500.
"""
import os
import sys


def approx_tokens(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    return (len(text) + 3) // 4, len(text.splitlines())


def main(argv):
    rows = []
    auto = 0
    for rel, budget in (("AGENTS.md", None), ("CLAUDE.md", None), ("START_HERE.md", 2000)):
        toks, lines = approx_tokens(rel)
        rows.append((rel, toks, lines, budget))
        if budget is None:
            auto += toks
    skill_toks, skill_lines = approx_tokens("skills/grill-lite/SKILL.md")
    total = auto + rows[2][1] + skill_toks
    ok = True
    for rel, toks, lines, budget in rows:
        flag = ""
        if budget is not None and toks > budget:
            flag = f" OVER>{budget}"
            ok = False
        print(f"{rel:28s} ~{toks:5d} tok  {lines:4d} lines{flag}")
    print(f"{'AGENTS+CLAUDE (auto-load)':28s} ~{auto:5d} tok  budget 1500" + (" OVER" if auto > 1500 else ""))
    if auto > 1500:
        ok = False
    print(f"{'skills/grill-lite/SKILL.md':28s} ~{skill_toks:5d} tok  {skill_lines:4d} lines (симуляция 1 навыка)")
    print(f"{'ИТОГО первая задача':28s} ~{total:5d} tok  budget 6500" + (" OVER" if total > 6500 else ""))
    if total > 6500:
        ok = False
    print("token_audit: " + ("OK" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
