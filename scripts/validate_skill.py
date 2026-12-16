import re, sys, os, yaml

SECRET_PATS = [r"API_KEY", r"api_key", r"SECRET_KEY", r"secret_key", r"PRIVATE_KEY",
               r"password\s*=", r"token\s*=\s*['\"]", r"ghp_", r"gho_", r"(?<![A-Za-z])sk-[A-Za-z0-9]{10,}"]
PLACEHOLDER = re.compile(r"YOUR_|REPLACE_|<your|example|placeholder|PLACEHOLDER", re.I)

def validate_skill(md, dir_name, all_names=None):
    res = []
    fail = lambda c, m: res.append(("FAIL", c, m))
    warn = lambda c, m: res.append(("WARN", c, m))
    m = re.match(r"^---\n(.*?)\n---\n?", md, re.S)
    if not m:
        fail("E_FM", "нет YAML frontmatter"); return res
    fm, body = m.group(1), md[m.end():]
    if re.search(r"<[a-zA-Z]+", fm): fail("E_XML", "XML в frontmatter (AST10)")
    try:
        meta = yaml.safe_load(fm) or {}
    except Exception as e:
        fail("E_FM", f"YAML не парсится: {e}"); return res
    name = str(meta.get("name", ""))
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        fail("E_NAME", f"name не по spec: {name!r}")
    elif name != dir_name:
        fail("E_NAME", f"name {name!r} != папка {dir_name!r}")
    if all_names and all_names.count(name) > 1: fail("E_DUP", f"name не уникален: {name}")
    desc = str(meta.get("description", "") or "").strip()
    if not 1 <= len(desc) <= 1024: fail("E_DESC", f"description {len(desc)} симв (нужно 1..1024)")
    if not str(meta.get("trigger", "") or "").strip(): fail("E_TRIGGER", "нет trigger (MUST)")
    if "## Ограничения" not in body and "## Boundaries" not in body: fail("E_BOUNDS", "нет ограничений (MUST)")
    if "Пример" not in body and "Example" not in body: fail("E_EXAMPLE", "нет примера (MUST)")
    for pat in SECRET_PATS:
        if any(re.search(pat, ln) and not PLACEHOLDER.search(ln) for ln in md.splitlines()):
            fail("E_SECRET", f"возможный секрет: {pat}"); break
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(meta.get("version", ""))): warn("W_VERSION", "version не SemVer")
    if not isinstance(meta.get("tags"), list) or not meta.get("tags"): warn("W_TAGS", "нет tags")
    if "tools" not in meta: warn("W_TOOLS", "нет tools")
    if "## Как использовать" not in body: warn("W_USAGE", "нет 'Как использовать'")
    if len(md.splitlines()) >= 500: warn("W_LINES", "тело >=500 строк")
    return res

def main(argv):
    path = argv[1] if len(argv) > 1 else "."
    md_path = os.path.join(path, "SKILL.md") if os.path.isdir(path) else path
    dir_name = os.path.basename(os.path.dirname(os.path.abspath(md_path)))
    md = open(md_path, encoding="utf-8").read()
    res = validate_skill(md, dir_name)
    for l, c, m in res: print(f"{l} {c}: {m}")
    fails = sum(1 for l, _, _ in res if l == "FAIL")
    print(f"{md_path}: {'FAIL' if fails else 'PASS'} ({fails} must-fix, {len(res)-fails} warn)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
