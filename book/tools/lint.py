#!/usr/bin/env python3
"""Style checks from STYLE.md section 12. Usage: tools/lint.py chapters/NN-*.md [...]"""
import csv, re, sys, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent
BANNED = r"\b(very|highly|extremely|powerful|elegant|simple|simply|just|remarkable|remarkably|compelling|seamless|seamlessly|leverage|leverages|cutting-edge|state-of-the-art|game-changing|arguably|somewhat|worth noting|it is important to note|in this section we|let us)\b"
FIGURATIVE = r"\b(worth only|is worth what|are worth what|survives the chain|survive the chain|earns? (?:its|their) place|buys you|buys them|pays for itself|the race to|wins\b|the whole point|at the end of the day|under the hood|holy grail|silver bullet|the market (?:punishes|rewards|knows|wants))"
CASE_STUDY = {22, 23, 24}
def chapter_num(p): 
    m = re.match(r"(\d+)-", p.name); return int(m.group(1)) if m else None
def strip_code(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)
def numbers_in_ledger():
    rows = list(csv.DictReader(open(ROOT/"NUMBERS.csv")))
    return {r["value"] for r in rows}
PARTS = {1:(1,3,13000),2:(4,8,26000),3:(9,13,28000),4:(14,17,24000),5:(18,20,21000),6:(21,24,20000),7:(25,27,24000),8:(28,29,12000),9:(30,30,3000)}
def terms():
    """(term, first-use chapter) rows from TERMS.md; rows without a numeric chapter are skipped."""
    out = []
    for line in (ROOT/"TERMS.md").read_text().split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[1].isdigit() and not cells[0].startswith("Term"):
            term = re.sub(r"[`*]", "", cells[0]).split("(")[0].strip()
            out.append((term, int(cells[1])))
    return out
def budget_share(n):
    for a, b, budget in PARTS.values():
        if a <= n <= b: return budget / (b - a + 1)
    return None
def main(paths):
    ledger = numbers_in_ledger(); failures = 0; term_rows = terms()
    for p in map(pathlib.Path, paths):
        n = chapter_num(p); text = p.read_text(); body = strip_code(text)
        prose = re.sub(r"^>.*$", "", body, flags=re.M)        # drop quotes
        prose = re.sub(r"<!--.*?-->", "", prose, flags=re.S)  # drop comments
        def report(rule, line_no, line):
            nonlocal failures; failures += 1
            print(f"{p.name}:{line_no}: {rule}: {line.strip()[:120]}")
        designed = False
        for i, line in enumerate(prose.split("\n"), 1):
            if re.match(r"^#", line):
                designed = "[Designed]" in line
            if n not in CASE_STUDY and re.search(r"\b(you|your|yours|yourself)\b", line, re.I):
                report("second person", i, line)
            if re.search(r"\?\s*$", line) or re.search(r"\?\s+[A-Z]", line):
                report("question", i, line)
            if re.search(BANNED, line, re.I):
                report("banned word", i, line)
            if re.search(FIGURATIVE, line, re.I):
                print(f"{p.name}:{i}: warn, figurative (rule 1a), human check: {line.strip()[:120]}")
            scrubbed = re.sub(r"\b(Chapters?|Sections?|Tables?|Figures?|Parts?|Appendix|Equation|eq\.)\s+[\d.,\s–to-]+", " ", line)
            scrubbed = re.sub(r"\((\d+\.\d+)\)", " ", scrubbed)
            for num in re.findall(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+\.\d+|\d+)(?=\s*(?:ns|µs|us|ms|s\b|%|MHz|GHz|×|ticks?|bytes?|contracts?|sessions?|windows?|clocks?|cycles?|packets?|lines|M\b|million|billion|bp|basis))", scrubbed):
                if num not in ledger:
                    report(f"number not in NUMBERS.csv ({num})", i, line)
                if designed:
                    report(f"number in [Designed] section ({num})", i, line)
        if n:  # chapter 0, the preface, previews terms and is exempt
            for term, first in term_rows:
                if n < first and re.search(r"\b" + re.escape(term) + r"\b", prose, re.I):
                    print(f"{p.name}: term '{term}' used before its defining chapter {first}"); failures += 1
            share = budget_share(n); wc = len(re.sub(r"```.*?```", "", prose, flags=re.S).split())
            if share and wc > 1.25 * share:
                print(f"{p.name}: {wc} words exceeds 125% of the chapter's share ({share:.0f}) of the part budget"); failures += 1
        for path in set(re.findall(r"`([A-Za-z0-9_./-]+\.(?:md|hpp|cpp|h|rs|ini|csv|sh|py))`", body)):
            r = subprocess.run(["git","-C",str(pathlib.Path.home()/"kaspar-hft"),"cat-file","-e",f"book-1.0:{path}"],capture_output=True)
            if r.returncode != 0:
                print(f"{p.name}: path not at book-1.0: {path}"); failures += 1
    print(f"{failures} finding(s)"); return 1 if failures else 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
