#!/usr/bin/env python3
"""Style checks from STYLE.md section 12. Usage: tools/lint.py chapters/NN-*.md [...]"""
import csv, re, sys, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent
BANNED = r"\b(very|highly|extremely|powerful|elegant|simple|simply|just|remarkable|remarkably|compelling|seamless|seamlessly|leverage|leverages|cutting-edge|state-of-the-art|game-changing|arguably|somewhat|worth noting|it is important to note|in this section we|let us)\b"
CASE_STUDY = {22, 23, 24}
def chapter_num(p): 
    m = re.match(r"(\d+)-", p.name); return int(m.group(1)) if m else None
def strip_code(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)
def numbers_in_ledger():
    rows = list(csv.DictReader(open(ROOT/"NUMBERS.csv")))
    return {r["value"] for r in rows}
def main(paths):
    ledger = numbers_in_ledger(); failures = 0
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
            scrubbed = re.sub(r"\b(Chapters?|Sections?|Tables?|Figures?|Parts?|Appendix|Equation|eq\.)\s+[\d.,\s–to-]+", " ", line)
            scrubbed = re.sub(r"\((\d+\.\d+)\)", " ", scrubbed)
            for num in re.findall(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+\.\d+|\d+)(?=\s*(?:ns|µs|us|ms|s\b|%|MHz|GHz|×|ticks?|bytes?|contracts?|sessions?|windows?|clocks?|cycles?|packets?|lines|M\b|million|billion|bp|basis))", scrubbed):
                if num not in ledger:
                    report(f"number not in NUMBERS.csv ({num})", i, line)
                if designed:
                    report(f"number in [Designed] section ({num})", i, line)
        for path in set(re.findall(r"`([A-Za-z0-9_./-]+\.(?:md|hpp|cpp|h|rs|ini|csv|sh|py))`", body)):
            r = subprocess.run(["git","-C",str(pathlib.Path.home()/"kaspar-hft"),"cat-file","-e",f"book-1.0:{path}"],capture_output=True)
            if r.returncode != 0:
                print(f"{p.name}: path not at book-1.0: {path}"); failures += 1
    print(f"{failures} finding(s)"); return 1 if failures else 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
