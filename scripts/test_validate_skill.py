import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate_skill import validate_skill

VALID = """---
name: test-skill
description: Does one clear thing. Use when the user asks for the thing or mentions keyword.
version: 1.0.0
author: t
license: MIT
tags: [meta]
trigger: keyword, thing, сделай вещь
tools: []
---
# Test Skill
## Назначение
One task.
## Как использовать
Используй test-skill.
## Пример
### Вход
сделай вещь
### Выход
результат
## Ограничения
- НЕ делает другое. Known limit: x.
## Ключевые файлы
| SKILL.md | инструкция |
"""
def codes(r, lvl): return {c for l, c, m in r if l == lvl}
def t_valid(): assert not codes(validate_skill(VALID, "test-skill"), "FAIL")
def t_no_trigger(): assert "E_TRIGGER" in codes(validate_skill(VALID.replace("trigger: keyword, thing, сделай вещь\n", ""), "test-skill"), "FAIL")
def t_no_bounds(): assert "E_BOUNDS" in codes(validate_skill(VALID.split("## Ограничения")[0], "test-skill"), "FAIL")
def t_bad_name(): assert "E_NAME" in codes(validate_skill(VALID.replace("name: test-skill", "name: Test_Skill"), "test-skill"), "FAIL")
def t_long_desc(): assert "E_DESC" in codes(validate_skill(VALID.replace("Does one clear thing. Use when the user asks for the thing or mentions keyword.", "x"*1100), "test-skill"), "FAIL")
def t_xml_fm(): assert "E_XML" in codes(validate_skill(VALID.replace("description: Does", "description: <script>Does"), "test-skill"), "FAIL")
def t_secret(): assert "E_SECRET" in codes(validate_skill(VALID + "\napi_key = 'abcd1234'\n", "test-skill"), "FAIL")
def t_no_example(): assert "E_EXAMPLE" in codes(validate_skill(VALID.replace("## Пример", "## Прочее"), "test-skill"), "FAIL")
def t_dup_name(): assert "E_DUP" in codes(validate_skill(VALID, "test-skill", ["test-skill", "test-skill"]), "FAIL")
def t_version_warn():
    r = validate_skill(VALID.replace("version: 1.0.0\n", ""), "test-skill")
    assert "W_VERSION" in codes(r, "WARN") and not codes(r, "FAIL")
TESTS = [t_valid,t_no_trigger,t_no_bounds,t_bad_name,t_long_desc,t_xml_fm,t_secret,t_no_example,t_dup_name,t_version_warn]
if __name__ == "__main__":
    f = e = 0
    for t in TESTS:
        try: t(); print("PASS", t.__name__)
        except AssertionError: f += 1; print("FAIL", t.__name__)
        except Exception as ex: e += 1; print("ERROR", t.__name__, ex)
    print(f"{len(TESTS)-f-e}/{len(TESTS)} pass, {f} fail, {e} error")
    sys.exit(1 if f or e else 0)
