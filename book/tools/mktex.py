#!/usr/bin/env python3
"""Generate latex/book.tex from OUTLINE.md. The document is the outline typeset as the book."""
import re, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
t = (ROOT/"OUTLINE.md").read_text()

def tex(s):
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in [("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_"), ("$", r"\$"), ("~", r"\textasciitilde{}")]:
        s = s.replace(a, b)
    s = re.sub(r"`([^`]+)`", r"\\texttt{\1}", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\\textbf{\1}", s)
    s = re.sub(r"\*([^*]+)\*", r"\\emph{\1}", s)
    s = s.replace("–", "--").replace("—", "---").replace("’", "'").replace("“", "``").replace("”", "''")
    s = s.replace("µ", r"\textmu{}").replace("§", r"\S")
    return s

chapters = []
for m in re.finditer(r"^### (\d+)\. (.+?)$\n\n\*Sources?: (.+?)\*\n\n(.+?)\n\n\*Length: (.+?)\*", t, re.M | re.S):
    chapters.append({"n": int(m.group(1)), "title": m.group(2).strip(),
                     "src": m.group(3).strip(), "body": m.group(4).strip(), "len": m.group(5).strip()})
apps = re.findall(r"^- \*\*([A-G])\. (.+?)\*\*(?: (.+?))?$", t, re.M)
budget = re.findall(r"^\| (\d+\..+?|Appendices|Total) \| ([\d,]+) \|$", t, re.M)

out = [r"""\documentclass[11pt,a4paper,oneside]{book}
\usepackage{fontspec}
\setmainfont{Times New Roman}
\usepackage[margin=1in]{geometry}
\usepackage{microtype}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage[hidelinks]{hyperref}
\usepackage{titlesec}
\titleformat{\chapter}[display]{\normalfont\Large\bfseries}{\chaptertitlename\ \thechapter}{10pt}{\Large}
\setcounter{secnumdepth}{2}
\linespread{1.08}
\begin{document}
\frontmatter
\begin{titlepage}
\centering
\vspace*{3cm}
{\LARGE\bfseries High-Frequency Trading Systems\par}
\vspace{6pt}
{\LARGE\bfseries From Market Data to Live Order\par}
\vspace{1.2cm}
{\large Building a Trading System with the Open-Source Kaspar-HFT Repository\par}
\vspace{2.5cm}
{\large Vincent Maciejewski (Mayeski)\par}
\vspace{4pt}
{\normalsize M2 Tech, Montreal\par}
\vfill
{\normalsize Outline draft, """ + datetime.date.today().isoformat() + r""". The chapters are not written: each\\
carries the plan of its content and the source it is drawn from.\par}
\end{titlepage}
\tableofcontents
\mainmatter
"""]

for c in chapters:
    out.append(r"\chapter{%s}" % tex(c["title"]))
    out.append(r"\noindent\textit{Source: %s}" % tex(c["src"]))
    out.append("")
    out.append(r"\bigskip")
    out.append(r"\noindent " + tex(c["body"]).replace("\n\n", "\n\n\\medskip\n\n\\noindent "))
    out.append("")
    out.append(r"\bigskip\noindent\textit{%s}" % tex(c["len"]))
    out.append("")

out.append(r"\appendix")
for letter, title, body in apps:
    out.append(r"\chapter{%s}" % tex(title))
    if body: out.append(r"\noindent " + tex(body))
    out.append("")

out.append(r"\backmatter")
out.append(r"\chapter{Word budget}")
out.append(r"\noindent\begin{tabular}{lr}\toprule Chapter & Words \\ \midrule")
for name, words in budget:
    out.append(r"%s & %s \\" % (tex(name), words))
out.append(r"\bottomrule\end{tabular}")
out.append(r"\end{document}")
(ROOT/"latex"/"book.tex").write_text("\n".join(out) + "\n")
print("latex/book.tex written:", len("\n".join(out).split("\n")), "lines,", len(chapters), "chapters,", len(apps), "appendices")
