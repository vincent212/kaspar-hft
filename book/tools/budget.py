#!/usr/bin/env python3
"""Words per chapter against the part budget in OUTLINE.md."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUPS = [(1,2,9000),(3,5,18000),(6,7,14000),(8,8,14000),(9,12,26000),(13,15,20000),(16,17,7000)]
def words(p):
    t = p.read_text(); t = re.sub(r"<!--.*?-->","",t,flags=re.S); t = re.sub(r"```.*?```","",t,flags=re.S)
    return len(t.split())
counts = {}
for p in sorted((ROOT/"chapters").glob("*.md")):
    n = int(re.match(r"(\d+)",p.name).group(1)); counts[n] = (p.name, words(p))
for a,b,budget in GROUPS:
    tot = sum(counts[n][1] for n in range(a,b+1) if n in counts)
    label = f"Chapters {a}-{b}" if b > a else f"Chapter {a}"
    print(f"{label:<16} {tot:>6} / {budget:>6}  ({100*tot/budget:5.1f}%)")
    for n in range(a,b+1):
        if n in counts: print(f"   {counts[n][0]:<50} {counts[n][1]:>6}")
