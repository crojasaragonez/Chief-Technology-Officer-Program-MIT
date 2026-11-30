#!/usr/bin/env python3
"""Convierte la salida en markdown de un prompt a LaTeX: md2tex.py entrada.md > salida.tex
Cubre lo que usan los informes: ## títulos, listas con -, **negrita**, `código`,
[texto](url) y URL sueltas."""
import re, sys

def esc(t):
    for a, b in (('\\', r'\textbackslash{}'), ('&', r'\&'), ('%', r'\%'), ('$', r'\$'),
                 ('#', r'\#'), ('_', r'\_'), ('₡', r'{\colones}')):
        t = t.replace(a, b)
    return t

def url(u):
    return u.replace('%', r'\%').replace('#', r'\#')

def inline(t):
    out, pos = [], 0
    pat = re.compile(r'\[([^\]]+)\]\((https?://[^)\s]+)\)|(https?://[^\s)]+)|`([^`]+)`')
    for m in pat.finditer(t):
        out.append(esc(t[pos:m.start()]))
        if m.group(1):
            out.append(r'\href{%s}{%s}' % (url(m.group(2)), esc(m.group(1))))
        elif m.group(3):
            u = m.group(3).rstrip('.,;')
            out.append(r'\url{%s}' % url(u) + m.group(3)[len(u):])
        else:
            out.append(r'\texttt{%s}' % esc(m.group(4)))
        pos = m.end()
    out.append(esc(t[pos:]))
    s = ''.join(out)
    return re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', s)

inlist = False
for line in open(sys.argv[1], encoding='utf-8').read().split('\n'):
    item = re.match(r'\s*[-*] (.*)', line)
    if item:
        if not inlist:
            print(r'\begin{itemize}[leftmargin=1.2em]'); inlist = True
        print(r'\item ' + inline(item.group(1)))
        continue
    if inlist and line.strip():
        print(r'\end{itemize}'); inlist = False
    if line.startswith('#'):
        print(r'\par\smallskip\textbf{\normalsize %s}\par' % inline(line.lstrip('# ')))
    elif line.strip():
        print(inline(line) + r'\par')
if inlist:
    print(r'\end{itemize}')
