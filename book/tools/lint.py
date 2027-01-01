#!/usr/bin/env python3
"""Style checks from STYLE.md section 12. Usage: tools/lint.py chapters/NN-*.md [...]"""
import csv, re, sys, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent
BANNED = r"\b(very|highly|extremely|powerful|elegant|simple(?! Binary Encoding)|simply|just|remarkable|remarkably|compelling|seamless|seamlessly|leverage|leverages|cutting-edge|state-of-the-art|game-changing|arguably|somewhat|worth noting|it is important to note|in this section we|let us)\b"
FIGURATIVE = r"\b(worth only|is worth what|are worth what|survives? (?:the chain|every link|each link)|link of the chain|links of the chain|earns? (?:its|their) place|buys you|buys them|pays for itself|the race to|wins\b|rests? on|rested on|resting on(?! the)|builds? on|built on(?! the)|hinges? on|turns? on|stems? from|flows? from|(?<!call )(?<!synchronous )\bchains?\b(?! of (?:synchronous|fast_send|calls))|(?<!PCIe )(?<!network )(?<!Ethernet )\blinks?\b(?! layer| speed| width)|the whole point|at the end of the day|under the hood|holy grail|silver bullet|the market (?:punishes|rewards|knows|wants))"
SLOP = r"\b(importantly|notably|crucially|fundamentally|at its core|it is worth noting|the key insight|the point is|it should be noted|needless to say|as one would expect|of course|insights?|landscape|journey|foundation(?:al)?|paradigm|ecosystem|lens|narrative|takeaways?|learnings|nuanced|sophisticated|rigorous(?:ly)?|robustly|this chapter (?:establishes|explores|examines|discusses|covers|introduces|lays)|in this chapter we|the (?:architecture|system|design|framework) (?:allows|enables|ensures|empowers)|the model captures)\b"
TUTORIAL = r"(In words:|What it means:|In plain terms|Think of |Imagine |put simply|in other words|that is to say|a first course|like a Boolean|weather simulator)"
COLLOQUIAL = r"\b(get|gets|got|getting|make sure|deal with|deals with|look at|looks at|come up with|end up|ends up|a lot|lots of|basically|kind of|sort of|pretty|huge(?! pages?)|tiny|really|stuff|things?\b(?! the)|ok|okay|isn't|doesn't|don't|can't|won't|it's|that's|there's|we're|they're)\b"
VISIBLE_NOTE = r"^\s*(?:>\s*)?(?:Status tag|Draft \d|Front matter|Stub, not drafted|To draw|TODO|FIXME|\*To draw)"
PROCESS = r"\b(annotated tag|in this draft|in the first draft|pending extraction|to be replaced|pull request|the branch(?! predictor)|commit [0-9a-f]{6,}|pushed to (?:origin|main|the remote)|the ledger|NUMBERS\.csv|TERMS\.md|the lint|production text)\b"
RELVERB = r"\b(fixes|fixed(?= (?:the|its|their|a|an|by|where|which|what|this|that|every|each|our)\b)|drives|driven by|shapes|shaped|informs|informed by|underpins|underpinned|grounds|grounded in|anchors|anchored|(?<!packet )captures|captured|enables|enabled|allows|allowed|ensures|ensured|supports|supported by|reflects|reflected|speaks to|addresses(?= (?:the|a|an|this|that|its|these|those|what|whether|how|only)\b)|leverages|leveraged)\b"
DEICTIC = r"\b(of this kind|such a system|such systems|these systems|the latter|the former|as above|this approach|the aforementioned|said system)\b"
COINED = r"\bthe (?:measured|shipped|generated|designed|stated|assembled|observed|recorded|configured|chosen|selected) (?:[a-z]+ )?(?:feed|actors?|handlers?|book|maker|system|path|rules?|components?|model|graph|layer|stage|order)\b"
PLACEVERB = r"\b(placed by|placed in the|situated in|located in|positioned as|framed as|framed by|cast as|set against the backdrop)\b"
UNIVERSAL = r"\b(each|every|all|no|always|never)\b"
ABOUT_BOOK = r"\b(this book|the book (?:describes|presents|covers|argues|treats|follows|shows|is about)|in this book|this chapter (?:describes|presents|covers|argues|treats|shows|states)|in this chapter)\b"
ACCESS = r"\b(unavailable to|not obtained|could not be obtained|was not available|paywalled|at second hand|this author|the present author|we could not read)\b"
WRITER_FACING = r"(owning chapter|owns it\b|at first use|first use|the ledger|stated once|referred to elsewhere|sentence ledger)"
PERISHABLE = r"(book-1\.\d+|\bat present\b|\bcurrently\b|\bto date\b|as of this writing|\bthe newest\b|\bso far\b|\brecently\b)"
CASE_STUDY = {22, 23, 24}
def syllables(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w: return 0
    if len(w) > 3 and w.endswith("e") and not w.endswith("le"): w = w[:-1]
    return max(1, len(re.findall(r"[aeiouy]+", w)))
def register(text):
    lines = [l for l in text.split("\n") if not l.startswith(("#", ">", "|", "<!--")) and not re.match(r"\s*([-*]|\d+\.)\s", l)]
    body = " ".join(lines); body = re.sub(r"```.*?```", " ", body, flags=re.S); body = re.sub(r"\$[^$]*\$", " X ", body)
    body = re.sub(r"\[@[^\]]*\]", " ", body)
    sents = [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", body) if len(s.split()) > 3]
    words = [w for s in sents for w in s.split()]
    if not sents or not words: return None
    syl = sum(syllables(w) for w in words); W, S = len(words), len(sents)
    return 0.39*W/S + 11.8*syl/W - 15.59, W/S, syl/W
def chapter_num(p): 
    m = re.match(r"(\d+)-", p.name); return int(m.group(1)) if m else None
def strip_code(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)
def numbers_in_ledger():
    rows = list(csv.DictReader(open(ROOT/"NUMBERS.csv")))
    return {r["value"] for r in rows}
GROUPS = [(1,1,17000),(2,2,17000),(3,3,16000),(4,4,9000),(5,5,17000),(6,6,14000),(7,7,12000),(8,8,15000),(9,9,9000),(10,10,18000),(11,11,14000),(12,12,12000),(13,13,9000)]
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
    for a, b, budget in GROUPS:
        if a <= n <= b: return budget / (b - a + 1)
    return None
def main(paths):
    ledger = numbers_in_ledger(); failures = 0; term_rows = terms()
    for p in map(pathlib.Path, paths):
        n = chapter_num(p); text = p.read_text(); body = strip_code(text)
        body = re.sub(r"^(#+ .*?)\s*<!--\s*\[Designed\]\s*-->", r"\1 [Designed]", body, flags=re.M)  # a status tag lives in a comment on the heading line (STYLE 1d); surface it for the number check before comments are dropped
        prose = re.sub(r"^>.*$", "", body, flags=re.M)        # drop quotes
        prose = re.sub(r"<!--.*?-->", "", prose, flags=re.S)  # drop comments
        def report(rule, line_no, line):
            nonlocal failures; failures += 1
            print(f"{p.name}:{line_no}: {rule}: {line.strip()[:120]}")
        designed = False; section_head = ""
        for i, line in enumerate(prose.split("\n"), 1):
            plain = re.sub(r"`[^`]*`|\$[^$]*\$", " ", line)
            if re.match(r"^#", line):
                designed = "[Designed]" in line; section_head = line
            if n not in CASE_STUDY and re.search(r"\b(you|your|yours|yourself)\b", line, re.I):
                report("second person", i, line)
            if re.search(r"\?\s*$", line) or re.search(r"\?\s+[A-Z]", line):
                report("question", i, line)
            if re.search(BANNED, plain, re.I):
                report("banned word", i, line)
            if re.search(PERISHABLE, line, re.I) and "Appendix A" not in section_head:
                report("time- or version-dependent statement (rule 1h)", i, line)
            if re.search(ACCESS, line, re.I):
                report("statement about the writer's access to a source (rule 1g)", i, line)
            if re.search(WRITER_FACING, line, re.I) and "Appendix A" not in section_head:
                report("writer-facing text (rule 1g)", i, line)
            if re.search(ABOUT_BOOK, line, re.I) and "author's statement" not in text.split("\n")[i-1]:
                report("sentence about the book (rule 1f)", i, line)
            if re.search(DEICTIC, plain, re.I):
                report("deictic back-reference (rule 3)", i, line)
            if re.search(COINED, line):
                print(f"{p.name}:{i}: warn, coined label (rule 3), classify or expand: {line.strip()[:120]}")
            if re.search(PLACEVERB, plain, re.I):
                report("verb of position without a position (rule 1e)", i, line)
            if re.search(RELVERB, plain, re.I):
                report("banned relation verb (rule 1e)", i, line)
            if re.search(UNIVERSAL, line, re.I) and not re.match(r"^#", line):
                print(f"{p.name}:{i}: warn, universal (rule 1e), enumerate the set: {line.strip()[:120]}")
            if re.search(r"C\+\+\s?(?:0x|1[147]|2[036])\b", line):
                report("C++ with standard suffix (rule 10)", i, line)
            if re.match(VISIBLE_NOTE, line):
                report("writer's note as visible text (rule 1d)", i, line)
            if re.search(PROCESS, line) and not re.search(r"^#+ .*(reference release|Appendix A)", section_head):
                report("process residue (rule 1d)", i, line)
            if re.search(TUTORIAL, line):
                report("tutorial register (rule 1c)", i, line)
            if re.search(COLLOQUIAL, plain, re.I):
                report("colloquial (rule 1c)", i, line)
            if re.search(SLOP, plain, re.I):
                report("slop marker (rule 1b)", i, line)
            if re.search(FIGURATIVE, line, re.I):
                print(f"{p.name}:{i}: warn, figurative (rule 1a), human check: {line.strip()[:120]}")
            scrubbed = re.sub(r"\b(Chapters?|Sections?|Tables?|Figures?|Parts?|Appendix|Equation|eq\.)\s+[\d.,\s–to-]+", " ", line)
            scrubbed = re.sub(r"\((\d+\.\d+)\)", " ", scrubbed)
            for num in re.findall(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+\.\d+|\d+)(?=\s*(?:ns|µs|us|ms|s\b|%|MHz|GHz|×|ticks?|bytes?|contracts?|sessions?|windows?|clocks?|cycles?|packets?|lines|M\b|million|billion|bp|basis))", scrubbed):
                if num not in ledger:
                    report(f"number not in NUMBERS.csv ({num})", i, line)
                if designed:
                    report(f"number in [Designed] section ({num})", i, line)
        reg = register(text)
        if reg:
            grade, wps, spw = reg
            if grade < 15 or wps < 24 or spw < 1.6:
                print(f"{p.name}: register floor (rule 1c) not met: FK grade {grade:.1f} (>=15), words/sentence {wps:.1f} (>=24), syllables/word {spw:.2f} (>=1.6)"); failures += 1
            else:
                print(f"{p.name}: register FK grade {grade:.1f}, words/sentence {wps:.1f}, syllables/word {spw:.2f}")
        if n is not None:  # the preface (0) is not exempt: it precedes every definition
            for term, first in term_rows:
                if n < first and re.search(r"(?<![\w-])" + re.escape(term) + r"(?![\w-])(?! period)", prose):  # case-sensitive: a capitalised name (Shadow-PPOV) is not the term (shadow)
                    print(f"{p.name}: term '{term}' used before its defining chapter {first}"); failures += 1
            share = budget_share(n); wc = len(re.sub(r"```.*?```", "", prose, flags=re.S).split())
            if share and wc > 1.25 * share:
                print(f"{p.name}: {wc} words exceeds 125% of the chapter's share ({share:.0f}) of its group's budget"); failures += 1
        ledger_path = p.with_suffix(".ledger.md")
        if ledger_path.exists():
            for j, row in enumerate(ledger_path.read_text().split("\n"), 1):
                cells = [c.strip() for c in row.strip().strip("|").split("|")]
                if len(cells) >= 3 and re.search(r"STYLE\.md|DRAFTING_PLAN\.md|TERMS\.md|NUMBERS\.csv", cells[2]):
                    print(f"{ledger_path.name}:{j}: ledger row sourced to a writer-facing file (rule 1g): {row.strip()[:100]}"); failures += 1
        for path in set(re.findall(r"`([A-Za-z0-9_./-]+\.(?:md|hpp|cpp|h|rs|ini|csv|sh|py))`", body)):
            r = subprocess.run(["git","-C",str(pathlib.Path.home()/"kaspar-hft"),"cat-file","-e",f"book-1.0:{path}"],capture_output=True)
            if r.returncode != 0:
                print(f"{p.name}: path not at book-1.0: {path}"); failures += 1
    print(f"{failures} finding(s)"); return 1 if failures else 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
