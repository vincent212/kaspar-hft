#!/usr/bin/env python3
"""Words per chapter against the part budget in OUTLINE.md."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUPS = [(1,1,17000),(2,2,17000),(3,3,16000),(4,4,9000),(5,5,17000),(6,6,14000),(7,7,12000),(8,8,15000),(9,9,9000),(10,10,18000),(11,11,14000),(12,12,12000),(13,13,9000)]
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
