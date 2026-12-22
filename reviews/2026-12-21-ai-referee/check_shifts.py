#!/usr/bin/env python3
"""Second planar run: is lambda_max * h bounded uniformly over grid alignment?
For each h, the domain is translated by random shifts in [0, h)^2 (a translate
of a smooth domain has the same chart constants), and lambda_max of (A, M) is
computed. Also: lambda_min,+ at h = 1/512 for the unshifted domains, and PMILU
with the other lexicographic convention (second coordinate most significant),
which changes only the unperturbed first vertex.  Imports check.py."""
import sys, math, time, importlib.util
import numpy as np, scipy.sparse as sp
spec = importlib.util.spec_from_file_location('chk', 'check.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
log = m.log

def pivots_first(g, a, s, scheme, par, first):
    """PMILU/RILU pivots with an arbitrary vertex as the unperturbed first one
    (only PMILU uses it). Vertex `first` must have no predecessor."""
    e = m.pivots(g, a, s, scheme, 0.0 if False else par, g['levels'])
    if scheme == 'RILU' or first == 0:
        return e
    # recompute with the other first vertex: rerun the recurrence by levels
    N = g['N']; r, c, w = g['edges']
    assert not np.any(c == first)
    e = np.zeros(N)
    lv = g['levels']; uniq = np.unique(lv)
    bylev = np.argsort(lv, kind='stable'); starts = np.searchsorted(lv[bylev], uniq)
    ends = np.append(starts[1:], N)
    elev = lv[c]; o = np.argsort(elev, kind='stable'); rc, cc, wc, elev = r[o], c[o], w[o], elev[o]
    es = np.searchsorted(elev, uniq); ee = np.searchsorted(elev, uniq, 'right')
    for k in range(len(uniq)):
        vs = bylev[starts[k]:ends[k]]
        er, ec, ew = rc[es[k]:ee[k]], cc[es[k]:ee[k]], wc[es[k]:ee[k]]
        sub = np.zeros(N)
        if len(er):
            np.add.at(sub, ec, ew/e[er]*s[er])
        e[vs] = (1+par)*a[vs] - sub[vs]
        if np.any(vs == first):
            e[first] = a[first]
    return e

rng = np.random.default_rng(20261221)
base = [('disk', 1.0, 1.0, 0.0, (0.0137, 0.0291)),
        ('ellipse', 1.0, 0.55, 0.4, (0.021, -0.017))]
plan = [(64, 6), (128, 6), (256, 6), (512, 4), (1024, 2)]
log("SHIFTS: domain scheme c 1/h  N  lmax*h over shifts (min / max)")
for name, A_, B_, th, c0 in base:
    for hinv, nsh in plan:
        h = 1/hinv
        shifts = [np.zeros(2)] + [rng.uniform(0, h, 2) for _ in range(nsh-1)]
        res = {}
        for sh in shifts:
            dom = m.Ellipse(name, A_, B_, th, tuple(np.array(c0)+sh))
            g = m.build2d(dom, h)
            A, a, s, W = m.assemble(g)
            for scheme in ('RILU', 'PMILU'):
                for c in (0.1, 1.0):
                    e = m.pivots(g, a, s, scheme, c*h*h, g['levels'])
                    assert e.min() > 0
                    T, L0 = m.precond(g, e)
                    want_min = (hinv == 512 and not sh.any())
                    lmax, lmin = m.spectrum(A, T, e, want_min)
                    res.setdefault((scheme, c), []).append(lmax*h)
                    if want_min:
                        log(f"  {name} {scheme} c={c} 1/h=512 unshifted: lmax={lmax:.4e} "
                            f"lmin+={lmin:.4f} kappa+*h={lmax/lmin*h:.4f}")
            if not sh.any() and hinv in (64, 256):
                # other lexicographic convention: second coordinate most significant
                I, J = g['I'], g['J']
                first = int(np.lexsort((I, J))[0])
                for c in (0.1, 1.0):
                    e2 = pivots_first(g, a, s, 'PMILU', c*h*h, first)
                    T2, _ = m.precond(g, e2)
                    lmax2, lmin2 = m.spectrum(A, T2, e2, hinv == 64)
                    log(f"  {name} PMILU c={c} 1/h={hinv} y-major first vertex: min_e={e2.min():.3e} "
                        f"lmax*h={lmax2*h:.4f} lmin+={lmin2:.4f}")
        for (scheme, c), v in res.items():
            log(f"{name:7s} {scheme:5s} c={c:<4g} 1/h={hinv:5d} N={g['N']:8d} "
                f"lmax*h min={min(v):.4f} max={max(v):.4f} ({len(v)} alignments)")
log("done")
