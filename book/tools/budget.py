#!/usr/bin/env python3
"""Words per chapter against the part budget in OUTLINE.md."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
PARTS = {1:(1,3,13000),2:(4,8,26000),3:(9,13,28000),4:(14,17,24000),5:(18,20,21000),6:(21,24,20000),7:(25,27,24000),8:(28,29,12000),9:(30,30,3000)}
def words(p):
    t = p.read_text(); t = re.sub(r"<!--.*?-->","",t,flags=re.S); t = re.sub(r"```.*?```","",t,flags=re.S)
    return len(t.split())
counts = {}
for p in sorted((ROOT/"chapters").glob("*.md")):
    n = int(re.match(r"(\d+)",p.name).group(1)); counts[n] = (p.name, words(p))
for part,(a,b,budget) in PARTS.items():
    tot = sum(counts[n][1] for n in range(a,b+1) if n in counts)
    print(f"Part {part}: {tot:>6} / {budget:>6}  ({100*tot/budget:5.1f}%)")
    for n in range(a,b+1):
        if n in counts: print(f"   {counts[n][0]:<50} {counts[n][1]:>6}")
