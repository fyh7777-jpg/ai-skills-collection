#!/usr/bin/env python3
"""Route-eval: корпус запросов с ожидаемыми навыками (scripts/evals_route.json).

Метрика: доля запросов, где любой из any_of попал в топ-N (N в кейсе).
Порог CI: >= 90% топ-3. Запуск: python3 scripts/test_route_evals.py [--verbose]
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import route as R  # noqa: E402

THRESHOLD = 0.90


def evaluate():
    cases = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                         "evals_route.json"), encoding="utf-8"))
    entries = R.collect_entries()
    rows = []
    for c in cases:
        original = R.tokenize(c["query"])
        qtokens = R.expand_synonyms(original)
        scored = sorted(((R.score_entry(e, qtokens, c["query"].lower(), original), e) for e in entries),
                        key=lambda x: (-x[0], x[1].path))
        top = [e.name for s, e in scored if s > 0][: c.get("top", 3)]
        ok = any(name in top for name in c["any_of"])
        rows.append((ok, c["query"], c["any_of"], top))
    return rows


def main(argv):
    verbose = "--verbose" in argv
    rows = evaluate()
    passed = sum(1 for ok, *_ in rows if ok)
    for ok, q, exp, top in rows:
        if verbose or not ok:
            print(f"{'PASS' if ok else 'FAIL'}  {q}\n      expected: {exp} | top: {top}")
    rate = passed / len(rows) if rows else 0
    print(f"route-evals: {passed}/{len(rows)} ({rate:.0%}) при пороге {THRESHOLD:.0%}")
    return 0 if rate >= THRESHOLD else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
