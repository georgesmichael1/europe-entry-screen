# -*- coding: utf-8 -*-
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import C, RANK_ORDER
from facts import F
from plan import TOP, NEAR, TESTS, ROUTES, BREAKERS, NEWS

HERE = os.path.dirname(os.path.abspath(__file__))
UPDATED = "2026-12-14T08:35:00+02:00"

by = {x["code"]: x for x in C}
rows = []
for i, code in enumerate(RANK_ORDER, start=1):
    d = dict(by[code]); d["rank"] = i; rows.append(d)

verdicts = {}
for r in rows:
    verdicts[r["verdict"]] = verdicts.get(r["verdict"], 0) + 1

out = {
 "countries.json": {"meta": {"updated": UPDATED, "screened": len(rows), "verdicts": verdicts,
   "rule": "Enter needs a revenue route that pays above capture and a connection route open to a new entrant. Watch means one of the two is missing. No means both are, or the market is closed.",
   "scores": "r revenue, k connection, d development, x exit, each 1 to 3, our judgement from the facts in facts.json"}, "countries": rows},
 "facts.json": {"meta": {"updated": UPDATED, "count": len(F), "note": "One row per published figure. Publisher, URL and the date the figure was checked at source. No row is our own sum or estimate."}, "facts": F},
 "top5.json": {"meta": {"updated": UPDATED}, "top": TOP, "near": NEAR},
 "tests.json": {"meta": {"updated": UPDATED, "countries": ["ES","PL","GR","IT","PT"]}, "tests": TESTS},
 "routes.json": {"meta": {"updated": UPDATED}, "routes": ROUTES},
 "breakers.json": {"meta": {"updated": UPDATED}, "breakers": BREAKERS},
 "news.json": {"meta": {"updated": UPDATED}, "news": NEWS},
}
for name, obj in out.items():
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)
print("ok", verdicts, len(F))
