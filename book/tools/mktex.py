#!/usr/bin/env python3
"""Generate latex/book.tex from OUTLINE.md. The document is the outline typeset as the book."""
import re, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
t = (ROOT/"OUTLINE.md").read_text()

def tex(s):
    parts = re.split(r"(\$[^$]+\$)", s)
    return "".join(p if p.startswith("$") else _tex(p) for p in parts)

def _tex(s):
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
\setsansfont{Avenir Next}
\usepackage[margin=1in]{geometry}
\usepackage{microtype}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{caption}
\usepackage{array}
\usepackage{calc}
\usepackage{fancyvrb}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\providecommand{\pandocbounded}[1]{#1}

\NewDocumentCommand\citeproctext{}{}
\NewDocumentCommand\citeproc{mm}{\begingroup\def\citeproctext{#2}\cite{#1}\endgroup}
\makeatletter
 \let\@cite@ofmt\@firstofone
 \def\@biblabel#1{}
 \def\@cite#1#2{{#1\if@tempswa , #2\fi}}
\makeatother
\newlength{\cslhangindent}
\setlength{\cslhangindent}{1.5em}
\newlength{\csllabelsep}
\setlength{\csllabelsep}{0.6em}
\newlength{\csllabelwidth}
\setlength{\csllabelwidth}{3em}
\newenvironment{CSLReferences}[2]
 {\begin{list}{}{%
  \setlength{\itemindent}{0pt}
  \setlength{\leftmargin}{0pt}
  \setlength{\parsep}{0pt}
  \ifodd #1
   \setlength{\leftmargin}{\cslhangindent}
   \setlength{\itemindent}{-1\cslhangindent}
  \fi
  \setlength{\itemsep}{#2\baselineskip}}}
 {\end{list}}
\newcommand{\CSLBlock}[1]{\hfill\break\parbox[t]{\linewidth}{\strut\ignorespaces#1\strut}}
\newcommand{\CSLLeftMargin}[1]{\parbox[t]{\csllabelsep}{\strut#1\strut}}
\newcommand{\CSLRightInline}[1]{\parbox[t]{\linewidth - \csllabelsep}{\strut#1\strut}}
\newcommand{\CSLIndent}[1]{\hspace{\cslhangindent}#1}


\usepackage{xcolor}
\usepackage{tikz}
\usetikzlibrary{calc}
\usepackage[hidelinks]{hyperref}
\usepackage{titlesec}
\usepackage{draftwatermark}
\DraftwatermarkOptions{text=DRAFT, fontsize=5cm, angle=55, color={[gray]{0.88}}, stamp=false}
\titleformat{\chapter}[display]{\normalfont\Large\bfseries}{\chaptertitlename\ \thechapter}{10pt}{\Large}
\setcounter{secnumdepth}{2}
\linespread{1.08}
\definecolor{ink}{HTML}{0B1A2E}
\definecolor{bid}{HTML}{2EC4B6}
\definecolor{ask}{HTML}{F4A259}
\definecolor{paper}{HTML}{F2F4F7}
\definecolor{mute}{HTML}{8A9BB3}
\begin{document}
\frontmatter
% ---------- cover ----------
\begin{titlepage}
\begin{tikzpicture}[remember picture, overlay]
\fill[ink] (current page.south west) rectangle (current page.north east);
% order-book ladder: bid depth to the left of the axis, ask depth to the right
\begin{scope}[shift={($(current page.center)+(0,-1.6)$)}, scale=1.7]
\foreach \i/\b/\a in {0/3.6/0.0, 1/2.9/0.0, 2/3.3/0.0, 3/2.1/0.0, 4/1.4/0.0, 5/0.9/0.0, 6/0.5/0.0}{
  \fill[bid, opacity={0.35+0.09*(6-\i)}] (-0.12,{-0.42*\i}) rectangle ({-0.12-\b},{-0.42*\i+0.3});}
\foreach \i/\a in {1/0.6, 2/1.1, 3/1.7, 4/2.4, 5/3.1, 6/2.6, 7/3.4}{
  \fill[ask, opacity={0.35+0.09*(\i-1)}] (0.12,{0.42*\i-0.3}) rectangle ({0.12+\a},{0.42*\i});}
\draw[paper, line width=0.6pt] (-7.5,0.12) -- (7.5,0.12);
\draw[paper, line width=0.6pt] (-7.5,-0.12) -- (7.5,-0.12);
\node[mute, font=\sffamily\scriptsize, anchor=east] at (-7.6,0) {bid};
\node[mute, font=\sffamily\scriptsize, anchor=west] at (7.6,0) {ask};
\end{scope}
% title block
\node[anchor=north west, text=paper, font=\sffamily\bfseries\fontsize{30}{36}\selectfont, text width=16cm, align=left]
  at ($(current page.north west)+(2.2cm,-3.2cm)$) {High-Frequency\\Trading Systems};
\node[anchor=north west, text=paper, font=\sffamily\fontsize{17}{22}\selectfont, text width=16cm]
  at ($(current page.north west)+(2.2cm,-6.4cm)$) {From Market Data to Live Order};
\node[anchor=north west, text=mute, font=\sffamily\fontsize{11.5}{15}\selectfont, text width=14cm]
  at ($(current page.north west)+(2.2cm,-7.5cm)$) {Building a Trading System with the Open-Source Kaspar-HFT Repository};
% author
\node[anchor=south west, text=paper, font=\sffamily\fontsize{14}{18}\selectfont]
  at ($(current page.south west)+(2.2cm,3.6cm)$) {Vincent Maciejewski (Mayeski)};
\node[anchor=south west, text=mute, font=\sffamily\fontsize{10.5}{14}\selectfont]
  at ($(current page.south west)+(2.2cm,3.0cm)$) {M2 Tech, Montreal};
% draft band
\fill[ask] ($(current page.south east)+(-6.2cm,2.9cm)$) rectangle ($(current page.south east)+(-2.2cm,3.7cm)$);
\node[text=ink, font=\sffamily\bfseries\fontsize{11}{14}\selectfont] at ($(current page.south east)+(-4.2cm,3.3cm)$) {DRAFT \ """ + datetime.date.today().isoformat() + r"""};
\end{tikzpicture}
\end{titlepage}
\DraftwatermarkOptions{stamp=true}
% ---------- title page ----------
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

parts = {}
for pm in re.finditer(r"^\*\*Part ([IVX]+)\. (.+?)\.\*\*", t, re.M):
    nxt = re.search(r"^### (\d+)\.", t[pm.end():], re.M)
    parts[int(nxt.group(1))] = pm.group(2)

import subprocess, glob, tempfile
def drafted(n):
    """A chapter file is drafted when it carries numbered sections (## N.M ...) rather than the stub's ## Brief."""
    for f in glob.glob(str(ROOT/"chapters"/("%02d-*.md" % n))):
        txt = pathlib.Path(f).read_text()
        if re.search(r"^## %d\.\d+ " % n, txt, re.M): return txt
    return None
def pandoc_body(md, n):
    md = "\n".join(l for l in md.split("\n") if not l.startswith("# "))         # our own \chapter carries the title
    md = re.sub(r"^## %d\.\d+ " % n, "## ", md, flags=re.M)                    # LaTeX numbers the sections
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f: f.write(md); path = f.name
    r = subprocess.run(["pandoc", path, "-f", "markdown", "-t", "latex", "--no-highlight", "--citeproc",
                        "--bibliography", str(ROOT/"REFS.bib"), "--top-level-division=chapter", "--wrap=none"],
                       capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr)
    body = r.stdout.replace("\\begin{longtable}[]{@{}", "\\small\\begin{longtable}[]{@{}").replace("\\def\\LTcaptype{none}", "").replace("\\phantomsection\\label{refs}", "\\section*{References}\\phantomsection\\label{refs}")
    return body

for c in chapters:
    if c["n"] in parts:
        out.append(r"\part{%s}" % tex(parts[c["n"]]))
    md = drafted(c["n"])
    rh = re.search(r"<!--\s*running-head:\s*(.*?)\s*-->", md) if md else None   # a short title for the page header, when the chapter file declares one
    out.append(r"\chapter[%s]{%s}" % (tex(rh.group(1)), tex(c["title"])) if rh else r"\chapter{%s}" % tex(c["title"]))
    if md:
        out.append(pandoc_body(md, c["n"])); out.append(""); continue
    out.append(r"\noindent\textit{Source: %s}" % tex(c["src"]))
    out.append("")
    out.append(r"\bigskip")
    out.append(r"\noindent " + tex(c["body"]).replace("\n\n", "\n\n\\medskip\n\n\\noindent "))
    out.append("")
    out.append(r"\bigskip\noindent\textit{%s}" % tex(c["len"]))
    out.append("")

out.append(r"\appendix")
def drafted_appendix(letter):
    for f in glob.glob(str(ROOT/"appendices"/(letter + "-*.md"))):
        return pathlib.Path(f).read_text()
    return None
for letter, title, body in apps:
    out.append(r"\chapter{%s}" % tex(title.rstrip(".")))
    md = drafted_appendix(letter)
    if md:
        md = "\n".join(l for l in md.split("\n") if not l.startswith("# "))
        md = re.sub(r"^## %s\.\d+ " % letter, "## ", md, flags=re.M)
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f: f.write(md); path = f.name
        r = subprocess.run(["pandoc", path, "-f", "markdown", "-t", "latex", "--no-highlight", "--citeproc",
                            "--bibliography", str(ROOT/"REFS.bib"), "--top-level-division=chapter", "--wrap=none"],
                           capture_output=True, text=True)
        if r.returncode: raise SystemExit(r.stderr)
        out.append(r.stdout.replace("\\def\\LTcaptype{none}", "").replace("\\phantomsection\\label{refs}", "\\section*{References}\\phantomsection\\label{refs}")); out.append(""); continue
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
