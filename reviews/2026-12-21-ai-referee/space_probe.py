#!/usr/bin/env python3
"""Where does the largest generalized eigenvector of (A, M) live on the small
3D grids of the paper's domain, and does lambda_max depend on the face-area
sampling?  Run after check.py; imports its builders."""
import sys, math, importlib.util
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla
spec = importlib.util.spec_from_file_location('chk', 'check.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
psi = m.make_psi()
def tuv(Z):
    return np.stack([Z[:, 0]+Z[:, 1]+Z[:, 2], Z[:, 0]-2*Z[:, 1]+Z[:, 2], Z[:, 0]-Z[:, 2]], 1)
for hinv, ns in ((8, 10), (8, 20), (12, 8), (12, 16), (16, 8), (16, 16)):
    h = 1/hinv
    g = m.build3d(h, ns, psi)
    A, a, s, W = m.assemble(g)
    c = 1.0; par = c*h*h
    e = m.pivots(g, a, s, 'PMILU', par, g['levels'])
    T, L0 = m.precond(g, e)
    M = (T @ sp.diags(1/e) @ T.T).tocsc()
    vals, vecs = spla.eigsh(A.tocsc(), k=1, M=M, sigma=None, which='LA',
                            Minv=spla.LinearOperator(A.shape, matvec=spla.splu(M).solve),
                            tol=1e-9)
    x = vecs[:, 0]
    wgt = x*x*np.asarray(M.diagonal()); wgt /= wgt.sum()
    top = np.argsort(-wgt)[:5]
    P = tuv(g['I']*h)
    F = P[:, 0]**2 - P[:, 1] + psi(P[:, 1]) + psi(P[:, 2])
    print(f"1/h={hinv} samples={ns}x{ns} N={g['N']} c=1 lmax={vals[0]:.4e} lmax*h={vals[0]*h:.3f}")
    for p in top:
        print(f"   share={wgt[p]:.3f} (t,u,v)=({P[p,0]:+.2f},{P[p,1]:+.2f},{P[p,2]:+.2f}) "
              f"F(center)={F[p]:+.3f} a_p={a[p]:.4f} s_p={s[p]:.4f} e_p={e[p]:.3e}")
    # mass of the eigenvector within distance ~ 2 cells of the boundary
    near = np.abs(F) < 2*h*10
    print(f"   eigenvector share in |F(center)| < 20h: {wgt[near].sum():.3f}")
    sys.stdout.flush()
