#!/usr/bin/env python3
"""Тесты генератора каталога и роутера. Запуск: python3 scripts/test_route_catalog.py"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generate_catalog as G  # noqa: E402
import route as R  # noqa: E402


def t_catalog_counts():
    c = G.build_catalog(".")
    assert c["total_top_level"] == 136, c["total_top_level"]
    assert c["counts"]["leaf"] + c["counts"]["bundle"] + c["counts"]["submodule"] == 136
    assert c["counts"]["submodule"] == 2
    assert c["classified"] == 136, [s["name"] for s in c["skills"] if not s["category"]]
    assert sum(v["count"] for v in c["categories"].values()) == 136
    assert c["skill_md_files_total"] >= 640


def t_catalog_files_fresh():
    c = G.build_catalog(".")
    on_disk = json.load(open("catalog.json", encoding="utf-8"))
    assert on_disk == c, "catalog.json устарел — запусти generate_catalog.py"
    md = open("CATALOG.md", encoding="utf-8").read()
    assert md == G.render_catalog_md(c), "CATALOG.md устарел"


def t_catalog_submodule():
    c = G.build_catalog(".")
    by = {s["name"]: s for s in c["skills"]}
    assert by["spec-kit"]["kind"] == "submodule" and by["spec-kit"]["skill_md"] is None
    assert by["spec-kit"]["upstream"].startswith("https://github.com/")
    assert by["spec-kit"]["init_command"].endswith("skills/spec-kit")
    assert by["grill-lite"]["lines"] > 100 and by["grill-lite"]["upstream"] is None
    assert by["agency-agents"]["kind"] == "submodule"
    assert by["claude-seo"]["kind"] == "bundle" and by["claude-seo"]["nested_count"] >= 20
    assert by["grill-lite"]["kind"] == "leaf"


def _top(query, limit=5):
    return [e.name for _s, e in R.route(query, limit=limit)]


def t_route_asr_ru():
    assert _top("распознать аудио и расшифровать запись")[0] == "asr"


def t_route_tts_ru():
    assert _top("озвучить текст голосом")[0] == "tts"


def t_route_plan():
    assert _top("написать план реализации по шагам")[0] == "writing-plans"


def t_route_browser():
    assert "playwright-skill" in _top("браузерное тестирование страницы", limit=3)


def t_route_xlsx():
    assert _top("excel spreadsheet")[0] == "xlsx"


def t_route_grill():
    assert _top("прожарь идею")[0] in ("grill-lite", "grill-me")


def t_route_no_transcription_collision():
    # transcription не должен поднимать translate-*
    names = _top("speech to text transcription audio")
    assert names[0] == "asr" and "translate-book" not in names[:3]


TESTS = [t_catalog_counts, t_catalog_files_fresh, t_catalog_submodule,
         t_route_asr_ru, t_route_tts_ru, t_route_plan, t_route_browser,
         t_route_xlsx, t_route_grill, t_route_no_transcription_collision]

if __name__ == "__main__":
    f = e = 0
    for t in TESTS:
        try:
            t()
            print("PASS", t.__name__)
        except AssertionError as ex:
            f += 1
            print("FAIL", t.__name__, ex if str(ex) else "")
        except Exception as ex:  # noqa: BLE001
            e += 1
            print("ERROR", t.__name__, ex)
    print(f"{len(TESTS)-f-e}/{len(TESTS)} pass, {f} fail, {e} error")
    sys.exit(1 if f or e else 0)
