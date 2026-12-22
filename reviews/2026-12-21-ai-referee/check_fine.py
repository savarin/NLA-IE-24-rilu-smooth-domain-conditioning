#!/usr/bin/env python3
"""Third planar run, for the slowest-settling case (RILU, c = 0.1): where on
the boundary does the top generalized eigenvector of (A, M) sit, and what is
lambda_max * h at h = 1/2048?  Imports check.py."""
import math, importlib.util
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla
spec = importlib.util.spec_from_file_location('chk', 'check.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
log = m.log
doms = [m.Ellipse('disk', 1.0, 1.0, 0.0, (0.0137, 0.0291)),
        m.Ellipse('ellipse', 1.0, 0.55, 0.4, (0.021, -0.017))]
c = 0.1
for dom in doms:
    for hinv in (256, 1024):
        h = 1/hinv
        g = m.build2d(dom, h); A, a, s, W = m.assemble(g)
        e = m.pivots(g, a, s, 'RILU', c*h*h, g['levels'])
        T, L0 = m.precond(g, e)
        lu = spla.splu(T, permc_spec='NATURAL', diag_pivot_thresh=0.0)
        luT = spla.splu(T.T.tocsc(), permc_spec='NATURAL', diag_pivot_thresh=0.0)
        sq = np.sqrt(e)
        S = spla.LinearOperator(A.shape, dtype=float,
                                matvec=lambda x: sq*lu.solve(A @ luT.solve(sq*x)))
        val, vec = spla.eigsh(S, k=1, which='LA', tol=1e-8, ncv=40, maxiter=20000)
        x = luT.solve(sq*vec[:, 0])          # generalized eigenvector
        # A-energy per vertex (half of each incident edge)
        r, cc, w = g['edges']
        en = np.zeros(g['N']); d2 = w*(x[r]-x[cc])**2
        np.add.at(en, r, d2/2); np.add.at(en, cc, d2/2); en /= en.sum()
        P = np.stack([g['I']*h, g['J']*h], 1) - dom.c
        ang = np.degrees(np.arctan2(P[:, 1], P[:, 0])) % 360
        hist, edges = np.histogram(ang, bins=24, range=(0, 360), weights=en)
        top = np.argsort(-hist)[:4]
        log(f"{dom.name} RILU c=0.1 1/h={hinv} lmax*h={val[0]*h:.4f}; energy share by polar angle "
            "(15-degree bins, largest four): " +
            ", ".join(f"{edges[k]:.0f}-{edges[k+1]:.0f}: {hist[k]:.2f}" for k in top))
        rad = np.hypot(P[:, 0], P[:, 1])
        log(f"   share within 10h of the centre-to-boundary extreme radius: "
            f"{en[rad > rad.max() - 10*h].sum():.2f}")
def level_solvers(g, e):
    """Triangular solves with T = L0 + E and T^T by sweeping grid levels
    (every forward edge goes up one level); avoids SuperLU at 13M unknowns."""
    r, c, w = g['edges']; lv = g['levels']; N = g['N']
    uniq = np.unique(lv)
    o = np.argsort(lv, kind='stable'); st = np.searchsorted(lv[o], uniq)
    en = np.append(st[1:], N)
    oc = np.argsort(lv[c], kind='stable'); rc, cc, wc = r[oc], c[oc], w[oc]
    sc = np.searchsorted(lv[cc], uniq); ec = np.searchsorted(lv[cc], uniq, 'right')
    orr = np.argsort(lv[r], kind='stable'); rr, cr, wr = r[orr], c[orr], w[orr]
    sr = np.searchsorted(lv[rr], uniq); er = np.searchsorted(lv[rr], uniq, 'right')
    def solveT(b):          # e_c y_c - sum_{r->c} w y_r = b_c, increasing levels
        y = b.astype(float).copy()
        for k in range(len(uniq)):
            a0, a1 = sc[k], ec[k]
            if a1 > a0:
                np.add.at(y, cc[a0:a1], wc[a0:a1]*y[rc[a0:a1]])
            v = o[st[k]:en[k]]; y[v] /= e[v]
        return y
    def solveTt(b):         # e_r y_r - sum_{r->c} w y_c = b_r, decreasing levels
        y = b.astype(float).copy()
        for k in range(len(uniq)-1, -1, -1):
            a0, a1 = sr[k], er[k]
            if a1 > a0:
                np.add.at(y, rr[a0:a1], wr[a0:a1]*y[cr[a0:a1]])
            v = o[st[k]:en[k]]; y[v] /= e[v]
        return y
    return solveT, solveTt

for dom in doms:
    for hinv in (1024, 2048):
        h = 1/hinv
        g = m.build2d(dom, h); A, a, s, W = m.assemble(g)
        e = m.pivots(g, a, s, 'RILU', c*h*h, g['levels'])
        sT, sTt = level_solvers(g, e)
        sq = np.sqrt(e)
        if hinv == 1024:    # cross-check the level solver against SuperLU
            T, L0 = m.precond(g, e)
            b = np.random.default_rng(3).standard_normal(g['N'])
            err = max(np.abs(T @ sT(b) - b).max(), np.abs(T.T @ sTt(b) - b).max())
            log(f"   level solver residual at 1/h=1024: {err:.1e}")
        S = spla.LinearOperator(A.shape, dtype=float,
                                matvec=lambda x: sq*sT(A @ sTt(sq*x)))
        lmax = spla.eigsh(S, k=1, which='LA', tol=1e-8, ncv=40, maxiter=20000,
                          return_eigenvectors=False)[0]
        log(f"{dom.name} RILU c=0.1 1/h={hinv} N={g['N']} min_e={e.min():.3e} lmax*h={lmax*h:.4f}")
log("done")
