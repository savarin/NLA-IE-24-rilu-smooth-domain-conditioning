"""Compare each split paper with the combined paper it came from.

Usage: python3 split_compare.py COMBINED.tex IE24.tex IE25.tex

1. Every proof environment of the combined paper: is it in a split paper
   byte for byte (after normalizing runs of whitespace)?  Where?
2. Every paragraph (blank-line separated) of each split paper: is it a
   verbatim paragraph of the combined paper?  If not, print it with the
   closest combined paragraph and a word-level diff, so new text is read.
"""
import re, sys, difflib

def read(p): return open(p, encoding='utf-8').read()
def norm(s): return re.sub(r'\s+', ' ', s).strip()

def body(t):
    a = t.find(r'\begin{document}'); b = t.find(r'\end{document}')
    return t[a:b]

def proofs(t):
    return [m.group(0) for m in re.finditer(r'\\begin\{proof\}.*?\\end\{proof\}', t, re.S)]

def paras(t):
    return [p for p in re.split(r'\n\s*\n', body(t)) if p.strip()]

comb, ie24, ie25 = (read(p) for p in sys.argv[1:4])
names = {'IE-24': ie24, 'IE-25': ie25}
nsplit = {k: norm(v) for k, v in names.items()}

print('== 1. Proof environments of the combined paper ==')
for i, pr in enumerate(proofs(comb), 1):
    n = norm(pr)
    where = [k for k, v in nsplit.items() if n in v]
    head = norm(pr)[:70]
    line = comb[:comb.find(pr)].count('\n') + 1
    print(f'proof {i:2d} (combined line {line:4d}): {", ".join(where) or "NOT FOUND VERBATIM"} | {head}')

cparas = [norm(p) for p in paras(comb)]
cset = set(cparas)
for k, t in names.items():
    print(f'\n== 2. {k}: paragraphs not verbatim in the combined paper ==')
    ps = paras(t)
    same = 0
    for p in ps:
        n = norm(p)
        if n in cset or n in norm(body(comb)):
            same += 1; continue
        best = max(cparas, key=lambda c: difflib.SequenceMatcher(None, c, n, autojunk=False).quick_ratio())
        r = difflib.SequenceMatcher(None, best.split(), n.split(), autojunk=False)
        line = t[:t.find(p)].count('\n') + 1
        print(f'\n--- {k} line {line}, similarity {r.ratio():.2f} ---')
        if r.ratio() < 0.5:
            print('NEW: ' + n)
        else:
            for op, i1, i2, j1, j2 in r.get_opcodes():
                if op != 'equal':
                    print(f'  {op}: [{" ".join(best.split()[i1:i2])}] -> [{" ".join(n.split()[j1:j2])}]')
    print(f'\n{k}: {same} of {len(ps)} paragraphs verbatim in the combined paper')

# 3. The other direction: combined-paper paragraphs found in neither split
#    paper verbatim, i.e. text that was dropped or rewritten.
print('\n== 3. Combined paper: paragraphs in neither split paper verbatim ==')
both = norm(body(ie24)) + ' ' + norm(body(ie25))
miss = 0
for p in paras(comb):
    n = norm(p)
    if n not in both:
        miss += 1
        line = comb[:comb.find(p)].count('\n') + 1
        print(f'--- combined line {line}: {n[:160]}')
print(f'{miss} of {len(paras(comb))} combined paragraphs not verbatim in either split paper')
