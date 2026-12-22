#!/usr/bin/env python3
"""Sanity check for the IE-24 / IE-25 preprint (paper/preprint.tex).

Builds the cut-cell Neumann matrix A of the catalog entries, the RILU and PMILU
pivots, and M = (L+E)E^{-1}(E+L^T), then reports pivot positivity and the
positive generalized spectrum of (A, M).

Plane: a disk and a rotated ellipse, c in {0.1, 1, 10}, h = 1/8 ... 1/H_MAX.
Face lengths are exact (convex quadratic domains; roots of a quadratic).
Space: the paper's domain t^2 - u + psi(u) + psi(v) < 0 on small grids, PMILU;
face areas approximated by n x n midpoint sampling. The spatial growth rate
h^(-12/11) along h = m^(-11) is far out of numerical reach and is not tested.

Usage: python3 check.py [h_max_inverse] > output
"""
import sys, time, math
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.integrate import quad

T0 = time.time()
def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)

# ---------------------------------------------------------------- 2D geometry
class Ellipse:
    """Open set {x : (x-c)^T Q (x-c) < 1}."""
    def __init__(self, name, a, b, theta, c):
        R = np.array([[math.cos(theta), -math.sin(theta)],
                      [math.sin(theta), math.cos(theta)]])
        self.Q = R @ np.diag([1/a**2, 1/b**2]) @ R.T
        self.c = np.array(c, float)
        self.name = name
        w = np.sqrt(np.diag(np.linalg.inv(self.Q)))  # half-widths of bounding box
        self.lo, self.hi = self.c - w, self.c + w

    def seg_quad(self, P0, D):
        """F(P0 + s D) = al s^2 + be s + ga, arrays of segments."""
        Q, c = self.Q, self.c
        X = P0 - c
        al = np.einsum('ni,ij,nj->n', D, Q, D)
        be = 2*np.einsum('ni,ij,nj->n', X, Q, D)
        ga = np.einsum('ni,ij,nj->n', X, Q, X) - 1
        return al, be, ga

    def seg_len_frac(self, P0, D):
        """Fraction of segment P0 + s D, s in [0,1], inside the open ellipse."""
        al, be, ga = self.seg_quad(P0, D)
        disc = be*be - 4*al*ga
        out = np.zeros(len(al))
        ok = disc > 0
        sq = np.sqrt(np.where(ok, disc, 0))
        s1 = (-be - sq)/(2*al); s2 = (-be + sq)/(2*al)
        lo = np.maximum(s1, 0); hi = np.minimum(s2, 1)
        out[ok] = np.clip(hi - lo, 0, 1)[ok]
        return out

    def seg_min(self, P0, D):
        al, be, ga = self.seg_quad(P0, D)
        s = np.clip(-be/(2*al), 0, 1)
        return al*s*s + be*s + ga

    def box_meets(self, lo, hi):
        """Closed box [lo,hi] meets the open ellipse (exact for convex F)."""
        inside_c = np.all((lo <= self.c) & (self.c <= hi), axis=1)
        m = np.full(len(lo), np.inf)
        corners = [(lo[:, 0], lo[:, 1]), (hi[:, 0], lo[:, 1]),
                   (hi[:, 0], hi[:, 1]), (lo[:, 0], hi[:, 1])]
        for k in range(4):
            P0 = np.stack(corners[k], 1); P1 = np.stack(corners[(k+1) % 4], 1)
            m = np.minimum(m, self.seg_min(P0, P1 - P0))
        return inside_c | (m < 0)

def build2d(dom, h):
    i0 = int(math.floor(dom.lo[0]/h)) - 2; i1 = int(math.ceil(dom.hi[0]/h)) + 2
    j0 = int(math.floor(dom.lo[1]/h)) - 2; j1 = int(math.ceil(dom.hi[1]/h)) + 2
    I, J = np.meshgrid(np.arange(i0, i1+1), np.arange(j0, j1+1), indexing='ij')
    I = I.ravel(); J = J.ravel()
    P = np.stack([I*h, J*h], 1)
    keep = dom.box_meets(P - h/2, P + h/2)
    I, J = I[keep], J[keep]
    # lexicographic order, first coordinate most significant
    order = np.lexsort((J, I)); I, J = I[order], J[order]
    N = len(I)
    key = {}
    ids = -np.ones((i1-i0+3, j1-j0+3), int)
    ids[I-i0, J-j0] = np.arange(N)
    def nb(di, dj):
        return ids[I-i0+di, J-j0+dj]
    right = nb(1, 0); top = nb(0, 1)
    # right face: x = (i+1/2)h, y in [(j-1/2)h, (j+1/2)h]
    P0 = np.stack([(I+0.5)*h, (J-0.5)*h], 1); D = np.tile([0.0, h], (N, 1))
    wR = dom.seg_len_frac(P0, D)
    P0 = np.stack([(I-0.5)*h, (J+0.5)*h], 1); D = np.tile([h, 0.0], (N, 1))
    wT = dom.seg_len_frac(P0, D)
    # a face with positive length in the domain must join two retained cells
    assert wR[right < 0].max(initial=0) < 1e-12 and wT[top < 0].max(initial=0) < 1e-12
    wR[right < 0] = 0; wT[top < 0] = 0
    rows, cols, vals = [], [], []
    for nbr, w in ((right, wR), (top, wT)):
        m = (nbr >= 0) & (w > 0)
        rows.append(np.arange(N)[m]); cols.append(nbr[m]); vals.append(w[m])
    return dict(N=N, I=I, J=J, fwd=[(right, wR), (top, wT)],
                edges=(np.concatenate(rows), np.concatenate(cols),
                       np.concatenate(vals)), levels=I+J)

# ------------------------------------------------------------ shared algebra
def assemble(g):
    N = g['N']; r, c, w = g['edges']
    W = sp.coo_matrix((w, (r, c)), shape=(N, N)).tocsr()
    W = W + W.T
    a = np.asarray(W.sum(1)).ravel()
    A = (sp.diags(a) - W).tocsr()
    s = np.zeros(N); np.add.at(s, r, w)
    return A, a, s, W

def pivots(g, a, s, scheme, par, levels):
    """Pivots in a topological order (by level = sum of indices); this equals
    the lexicographic recurrence because every predecessor is one level lower.
    The first lexicographic vertex is index 0."""
    N = g['N']; r, c, w = g['edges']   # r -> c forward edges, weight w
    e = np.zeros(N)
    # predecessor lists
    order = np.argsort(c, kind='stable')
    rc, cc, wc = r[order], c[order], w[order]
    lv = levels
    uniq = np.unique(lv)
    bylev = np.argsort(lv, kind='stable')
    starts = np.searchsorted(lv[bylev], uniq)
    ends = np.append(starts[1:], N)
    # edge lists grouped by the level of the target
    elev = lv[cc]
    eorder = np.argsort(elev, kind='stable')
    rc, cc, wc, elev = rc[eorder], cc[eorder], wc[eorder], elev[eorder]
    estarts = np.searchsorted(elev, uniq); eends = np.searchsorted(elev, uniq, 'right')
    for k, L in enumerate(uniq):
        vs = bylev[starts[k]:ends[k]]
        er = rc[estarts[k]:eends[k]]; ec = cc[estarts[k]:eends[k]]; ew = wc[estarts[k]:eends[k]]
        sub = np.zeros(N)
        if len(er):
            if np.any(e[er] <= 0):
                raise RuntimeError("nonpositive predecessor pivot")
            if scheme == 'RILU':
                term = ew/e[er]*(ew + (1-par)*(s[er]-ew))
            else:
                term = ew/e[er]*s[er]
            np.add.at(sub, ec, term)
        if scheme == 'RILU':
            e[vs] = a[vs] - sub[vs]
        else:
            e[vs] = (1+par)*a[vs] - sub[vs]
            if np.any(vs == 0):
                e[0] = a[0]  # unperturbed first pivot (vertex 0 has no predecessor)
    assert not np.any(c == 0)
    return e

def precond(g, e):
    N = g['N']; r, c, w = g['edges']
    # lower triangular part: entry (c, r) = -w for r -> c (r earlier in the order)
    L0 = sp.coo_matrix((-w, (c, r)), shape=(N, N)).tocsr()
    T = (L0 + sp.diags(e)).tocsc()
    return T, L0

def spectrum(A, T, e, want_min=True):
    N = A.shape[0]
    lu = spla.splu(T, permc_spec='NATURAL', diag_pivot_thresh=0.0)
    luT = spla.splu(T.T.tocsc(), permc_spec='NATURAL', diag_pivot_thresh=0.0)
    sq = np.sqrt(e)
    # M = G G^T with G = T E^{-1/2}; S = G^{-1} A G^{-T}
    def Sv(x):
        y = luT.solve(sq*x)        # G^{-T} x = T^{-T} E^{1/2} x
        z = A @ y
        return sq*lu.solve(z)      # G^{-1} z = E^{1/2} T^{-1} z
    S = spla.LinearOperator((N, N), matvec=Sv, dtype=float)
    lmax = spla.eigsh(S, k=1, which='LA', tol=1e-8, return_eigenvectors=False,
                      maxiter=20000, ncv=40)[0]
    lminp = np.nan
    if want_min:
        M = (T @ sp.diags(1/e) @ T.T).tocsc()
        sig = -1e-3
        vals = spla.eigsh(A.tocsc(), k=2, M=M, sigma=sig, which='LM',
                          return_eigenvectors=False, tol=1e-10)
        vals = np.sort(vals)
        lminp = vals[1]
        if abs(vals[0]) > 1e-6:
            log("  warning: zero eigenvalue not found, got", vals)
    return lmax, lminp

def algebra_checks(A, a, s, e, g, scheme, par, W):
    """Identities used in the proofs: (Menergy) and, for PMILU, M1 = delta
    and sum k^2/e = sum delta (Lemma 'Transport and killing')."""
    T, L0 = precond(g, e)
    N = len(e)
    k = e - s
    M = T @ sp.diags(1/e) @ T.T
    out = {}
    if scheme == 'PMILU':
        delta = par*a.copy(); delta[0] = 0
        out['M1-delta'] = np.max(np.abs(M @ np.ones(N) - delta))
        out['killed-mass'] = abs(np.sum(k*k/e) - delta.sum())/max(delta.sum(), 1e-300)
    rng = np.random.default_rng(1)
    x = rng.standard_normal(N)
    Ax = x @ (A @ x); Mx = x @ (M @ x); Nx = np.sum(a*x*x)
    out['Menergy slack (>=0)'] = (Ax + par*Nx - Mx)/Ax
    return out

# ------------------------------------------------------------- C17 check
def check_C17(trials=200000, seed=7):
    """Random test of z_j^2 <= 4 D_t for the transfer matrix R_t of the
    tangency section, both branches (l = j with a in [1/2,1); l = j-1 with
    a = 1/2), and the cross-term coefficient bound."""
    rng = np.random.default_rng(seed)
    worst = {'l=j': 0.0, 'l=j-1': 0.0, 'l=j-1,a!=1/2 (not used)': 0.0}
    n = 8
    for _ in range(trials):
        z = rng.standard_normal(n) * rng.exponential(1, n)
        for case in worst:
            if case == 'l=j':
                a = rng.uniform(0.5, 1.0)
                w = [(1-a)*z[0] + 0.5*z[1]] + [0.5*(z[i]+z[i+1]) for i in range(1, n-1)] + [0.5*z[n-1]]
            else:
                a = 0.5 if case == 'l=j-1' else rng.uniform(0.5, 1.0)
                w = [a*z[0], (1-a)*z[0] + 0.5*z[1]] + [0.5*(z[i]+z[i+1]) for i in range(1, n-1)] + [0.5*z[n-1]]
            D = np.sum(z*z) - np.sum(np.square(w))
            worst[case] = max(worst[case], z[0]**2/max(D, 1e-300))
    return worst

# ------------------------------------------------------------------- 3D
def make_psi():
    def f2(sv):
        return math.exp(-1/(sv-1)) if sv > 1 else 0.0
    grid = np.linspace(0, 12, 6001)
    vals = np.zeros_like(grid)
    for n, sv in enumerate(grid):
        if sv > 1:
            vals[n] = quad(lambda q: (sv-q)*f2(q), 1, sv, limit=200)[0]
    def psi(x):
        return np.interp(np.abs(x), grid, vals)
    return psi

def build3d(h, nsamp, psi):
    def F(Z):
        t = Z[..., 0]+Z[..., 1]+Z[..., 2]
        u = Z[..., 0]-2*Z[..., 1]+Z[..., 2]
        v = Z[..., 0]-Z[..., 2]
        return t*t - u + psi(u) + psi(v)
    # bounding box: z2 = (t-u)/3, z1+z3 = (2t+u)/3, z1-z3 = v with
    # |t| < 1.7, 0 < u < 6.3, |v| < 5 on the domain (checked by sampling)
    lo = np.array([-3.5, -2.8, -3.5]); hi = np.array([5.0, 0.8, 5.0])
    rng_ = [np.arange(int(math.floor(lo[d]/h)), int(math.ceil(hi[d]/h))+1) for d in range(3)]
    I = np.stack(np.meshgrid(*rng_, indexing='ij'), -1).reshape(-1, 3)
    # prefilter: a cell meeting the domain has F(center) < |grad F| * sqrt(3)/2 * h,
    # and |grad F| < 30 near the domain; keep a generous margin
    I = I[F(I*h) < 30*h]
    sgrid = (np.arange(nsamp)+0.5)/nsamp - 0.5
    S1, S2 = np.meshgrid(sgrid, sgrid, indexing='ij'); S1 = S1.ravel(); S2 = S2.ravel()
    fw = np.zeros((len(I), 3))
    for d in range(3):
        o = [x for x in range(3) if x != d]
        for b0 in range(0, len(I), 20000):
            Ib = I[b0:b0+20000]
            Zs = np.zeros((len(Ib), len(S1), 3))
            Zs[:, :, d] = (Ib[:, d:d+1] + 0.5)*h
            Zs[:, :, o[0]] = (Ib[:, o[0]:o[0]+1] + S1[None, :])*h
            Zs[:, :, o[1]] = (Ib[:, o[1]:o[1]+1] + S2[None, :])*h
            fw[b0:b0+20000, d] = (F(Zs) < 0).mean(1)
    lut = {tuple(x): n for n, x in enumerate(I)}
    keep = fw.sum(1) > 0
    for d in range(3):
        e_ = np.zeros(3, int); e_[d] = 1
        for n in np.nonzero(fw[:, d] > 0)[0]:
            keep[lut[tuple(I[n]+e_)]] = True
    I = I[keep]; fw = fw[keep]
    order = np.lexsort((I[:, 2], I[:, 1], I[:, 0])); I = I[order]; fw = fw[order]
    N = len(I)
    lut = {tuple(x): n for n, x in enumerate(I)}
    rows, cols, vals = [], [], []
    for d in range(3):
        e_ = np.zeros(3, int); e_[d] = 1
        for n in np.nonzero(fw[:, d] > 0)[0]:
            rows.append(n); cols.append(lut[tuple(I[n]+e_)]); vals.append(fw[n, d])
    return dict(N=N, I=I, edges=(np.array(rows), np.array(cols), np.array(vals)),
                levels=I.sum(1))

# --------------------------------------------------------------- driver
def main():
    hmax_inv = int(sys.argv[1]) if len(sys.argv) > 1 else 256
    log("numpy", np.__version__, "scipy", sp.__name__ and __import__('scipy').__version__)
    log("C17 random test (max of z_j^2 / D_t; the paper claims <= 4 for the two used cases):")
    for kk, vv in check_C17().items():
        log(f"  {kk:28s} {vv:.4f}")
    doms = [Ellipse('disk', 1.0, 1.0, 0.0, (0.0137, 0.0291)),
            Ellipse('ellipse', 1.0, 0.55, 0.4, (0.021, -0.017))]
    hs = [2**-k for k in range(3, 20) if 2**k <= hmax_inv]
    cs = [0.1, 1.0, 10.0]
    log("PLANE: columns = domain scheme c 1/h N min_e min_k lmax lmin+ kappa+ kappa+*h lmax*h")
    for dom in doms:
        for h in hs:
            g = build2d(dom, h)
            A, a, s, W = assemble(g)
            assert np.allclose(A @ np.ones(g['N']), 0)
            ncomp = sp.csgraph.connected_components(W, directed=False)[0]
            for scheme in ('RILU', 'PMILU'):
                for c in cs:
                    par = c*h*h
                    e = pivots(g, a, s, scheme, par, g['levels'])
                    k = e - s
                    T, L0 = precond(g, e)
                    want_min = g['N'] <= 300000
                    lmax, lmin = spectrum(A, T, e, want_min)
                    kap = lmax/lmin
                    log(f"{dom.name:7s} {scheme:5s} c={c:<5g} 1/h={round(1/h):4d} N={g['N']:7d} "
                        f"comp={ncomp} min_e={e.min():.3e} min_k={k.min():.2e} "
                        f"lmax={lmax:.4e} lmin+={lmin:.4f} kappa+={kap:.4e} "
                        f"kappa*h={kap*h:.4f} lmax*h={lmax*h:.4f}")
                    if h == hs[1] and c == 1.0:
                        log("   identities:", algebra_checks(A, a, s, e, g, scheme, par, W))
    log("SPACE (paper's domain, PMILU, face areas by midpoint sampling):")
    psi = make_psi()
    for hinv, ns in ((4, 12), (6, 12), (8, 10), (12, 8), (16, 8)):
        h = 1/hinv
        g = build3d(h, ns, psi)
        A, a, s, W = assemble(g)
        ncomp = sp.csgraph.connected_components(W, directed=False)[0]
        for c in cs:
            par = c*h*h
            e = pivots(g, a, s, 'PMILU', par, g['levels'])
            k = e - s
            T, L0 = precond(g, e)
            lmax, lmin = spectrum(A, T, e, True)
            ids = algebra_checks(A, a, s, e, g, 'PMILU', par, W)
            log(f"space   PMILU c={c:<5g} 1/h={hinv:3d} N={g['N']:6d} comp={ncomp} "
                f"min_e={e.min():.3e} min_k(p>1)={k[1:].min():.2e} lmax={lmax:.4e} "
                f"lmin+={lmin:.4f} kappa+={lmax/lmin:.4e} kappa*h={lmax/lmin*h:.4f} "
                f"M1-delta={ids['M1-delta']:.1e} killed-mass-rel={ids['killed-mass']:.1e}")
    log("done")

if __name__ == '__main__':
    main()
