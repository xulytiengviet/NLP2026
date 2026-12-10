"""Recompute inventory; no HTTP requests."""
import json
from pathlib import Path
from collections import Counter
r=json.loads(Path(__file__).with_name("registry.json").read_text(encoding="utf-8"))
g=Counter(x["task"] for x in r)
s=Counter(x["status"] for x in r)
assert len(r)==71 and len(g)==14
assert len({x["id"] for x in r})==71
assert sum(n<=2 for n in g.values())==5
assert g["QA/MRC"]+g["Legal"]==29
assert sum(g[k] for k in ["POS","NER","WS","Parsing","RE","STS","NLI"])==20
assert all(not x["download_tested"] for x in r)
print("Rows:",len(r),"Groups:",len(g),"Counts:",dict(g),"Status:",dict(s))
print("QA+Legal share:",round(29/71*100,2),"%; <=2:",sum(n<=2 for n in g.values()))
