"""Recompute every new or changed number in the IE-24 / IE-25 revision (exact arithmetic).

Run: python3 revision_numbers.py.  Each line prints the paper's claim and the computed value.
"""
from fractions import Fraction as Fr
import math

def check(label, claimed, computed):
    ok = claimed == computed
    print(f"{'ok  ' if ok else 'FAIL'} {label}: paper {claimed}, computed {computed}")
    return ok

def pivots(w, method, par):
    """RILU / perturbed MILU pivots, first pivot unperturbed, on symmetric weights w."""
    n = len(w); a = [sum(w[p]) for p in range(n)]
    s = [sum(w[p][q] for q in range(p + 1, n)) for p in range(n)]
    e = []
    for p in range(n):
        if p == 0:
            e.append(a[0]); continue
        preds = [q for q in range(p) if w[p][q] > 0]
        if method == 'RILU':
            e.append(a[p] - sum(w[p][q] / e[q] * (w[p][q] + (1 - par) * (s[q] - w[p][q])) for q in preds))
        else:
            e.append((1 + par) * a[p] - sum(w[p][q] / e[q] * s[q] for q in preds))
    k = [e[p] - s[p] for p in range(n)]
    lam = [k[p] / e[p] for p in range(n)]
    if method == 'RILU':
        d = [par * sum(w[p][q] * (s[q] - w[p][q]) / e[q] for q in range(p) if w[p][q] > 0) for p in range(n)]
    else:
        d = [Fr(0) if p == 0 else par * a[p] for p in range(n)]
    return a, s, e, k, lam, d

def factor(w, e):
    """M = (E+L0) E^-1 (E+L0^T) with L0 the strictly lower part of A."""
    n = len(w)
    A = [[(sum(w[p]) if p == q else -w[p][q]) for q in range(n)] for p in range(n)]
    U = [[(e[p] if p == q else (A[p][q] if q > p else Fr(0))) for q in range(n)] for p in range(n)]
    M = [[sum(U[r][p] * U[r][q] / e[r] for r in range(n)) for q in range(n)] for p in range(n)]
    return A, M

one, half = Fr(1), Fr(1, 2)
allok = True
print("== IE-24 page one and Section 3: branch w12 = w13 = 1, w23 = 0, RILU")
branch = [[0, one, one], [one, 0, 0], [one, 0, 0]]
for r in (half, Fr(0)):
    a, s, e, k, lam, d = (pivots(branch, 'RILU', r) if r else (None,) * 6)
    if r == 0:
        e = [Fr(2), 1 - (1 + (1 - r)) / 2, 1 - (1 + (1 - r)) / 2]   # the sink expressions at r = 0
        allok &= check("e at r=0 (expressions)", [Fr(2), Fr(0), Fr(0)], e)
        continue
    allok &= check("e1 = 1+1", Fr(2), e[0])
    allok &= check("e2 = e3 = r/2 at r=1/2", [Fr(1, 4)] * 2, e[1:])
    allok &= check("s", [Fr(2), Fr(0), Fr(0)], s)
    allok &= check("k", [0, Fr(1, 4), Fr(1, 4)], k)
    allok &= check("delta", [0, Fr(1, 4), Fr(1, 4)], d)
    allok &= check("lambda", [0, one, one], lam)
    allok &= check("row sums a (log C37)", [Fr(2), one, one], a)

print("== Both papers, Section 2.1 / IE-25 Sections 1, 3, 4: unit chain, perturbed MILU")
chain = [[0, one, 0], [one, 0, one], [0, one, 0]]
a, s, e, k, lam, d = pivots(chain, 'PMILU', half)
allok &= check("e at eps=1/2", [one, Fr(2), one], e)
allok &= check("k", [0, one, one], k)
allok &= check("lambda", [0, half, one], lam)
allok &= check("delta", [0, one, half], d)
A, M = factor(chain, e)
ones = [one] * 3
Aone = sum(ones[p] * A[p][q] * ones[q] for p in range(3) for q in range(3))
Mone = sum(ones[p] * M[p][q] * ones[q] for p in range(3) for q in range(3))
allok &= check("calA(1)", Fr(0), Aone)
allok &= check("calM(1) = 0+1/2+1", Fr(3, 2), Mone)
allok &= check("row sums of M = delta", [0, one, half], [sum(M[p]) for p in range(3)])
allok &= check("killed masses k^2/e", [0, half, one], [k[p] ** 2 / e[p] for p in range(3)])
allok &= check("sum of killed masses = sum of sources", Fr(3, 2), sum(d))
for eps in (Fr(1, 3), Fr(2), Fr(7, 5)):
    a, s, e, *_ = pivots(chain, 'PMILU', eps)
    allok &= check(f"e2, e3 at eps={eps}", [1 + 2 * eps, eps * (3 + 2 * eps) / (1 + 2 * eps)], e[1:])
    allok &= check(f"e3 = 1+eps-1/(1+2eps) at eps={eps}", 1 + eps - 1 / (1 + 2 * eps), e[2])

print("== IE-24 Section 3: interior cell, children 1 and 3, parent 2")
allok &= check("calE contribution 2*0^2", 0, 2 * (2 - Fr(1 + 3, 2)) ** 2)
allok &= check("calN contribution 4*2^2", 16, 4 * 2 ** 2)
print("== IE-24 Section 4")
allok &= check("offset radius of unit disk at h=1/10", Fr(7, 10), 1 - 3 * Fr(1, 10))
allok &= check("bilinear value at centre", one, Fr(0 + 1 + 1 + 2, 4))
# integral_0^1 ((1-t)a + t b)^2 dt = (a^2+ab+b^2)/3, by exact polynomial integration
c_aa = Fr(1, 3); c_ab = 2 * (Fr(1, 2) - Fr(1, 3)); c_bb = Fr(1, 3)
allok &= check("coefficients of a^2, ab, b^2", [Fr(1, 3)] * 3, [c_aa, c_ab, c_bb])
print("== IE-24 Sections 5, 7, 8")
allok &= check("cutoff 1/2 * 4", Fr(2), half * 4)
allok &= check("S contribution: children 1,3, parent 3", 6, 3 * ((3 - 1) + (3 - 3)))
allok &= check("S contribution as s_p X_p f_p", 6, 2 * 3 * (3 - 2))
allok &= check("thin cell (Y,Z,F)", (2, 3, 0), (2, 5 - 2, 2 - 2))
j = lambda t: min(i for i in range(-5, 10) if 2 * i > t)          # g(x)=x: test 2i > t
allok &= check("j0, j1, j2 for g(x)=x", (1, 1, 2), (j(0), j(1), j(2)))
a_ = half; z = [Fr(2), Fr(0), Fr(0), Fr(0)]
p = [a_] + [half] * 4                                            # p_j = a, p_i = 1/2 after
Rz = [(1 - p[i]) * z[i] + p[i + 1] * (z[i + 1] if i + 1 < len(z) else 0) for i in range(len(z))]
allok &= check("R_t z", [one, 0, 0, 0], Rz)
allok &= check("D_t = |z|^2 - |Rz|^2", Fr(3), sum(x * x for x in z) - sum(x * x for x in Rz))
lb = a_ * (1 - a_) * z[0] ** 2 + half * (a_ - half) * z[1] ** 2 + half * (1 - a_) * (z[0] - z[1]) ** 2
print(f"     (Lemma 8.1 lower bound terms shown give {lb} <= D_t = 3)")
print("== IE-25 Sections 5-8")
det = 1 * ((-2) * (-1) - 1 * 0) - 1 * (1 * (-1) - 1 * 1) + 1 * (1 * 0 - (-2) * 1)
allok &= check("det of (t,u,v) rows (1,1,1),(1,-2,1),(1,0,-1)", 6, det)
m = 2
allok &= check("(H,L,W,B,D) at m=2", (2048, 1024, 512, 64, 32), (m**11, m**10, m**9, m**6, m**5))
H, L, W = m**11, m**10, m**9
allok &= check("b(L) = L^2/H = W", W, Fr(L * L, H))
w1, w2 = Fr(1), Fr(0)
allok &= check("drift 2(w1-w2)/(2w1+w2) at w2=0", one, 2 * (w1 - w2) / (2 * w1 + w2))
T, U, V = 0, 3, 1
n2 = Fr(T - U, 3); s13 = Fr(2 * T + U, 3); n1 = (s13 + V) / 2; n3 = (s13 - V) / 2
allok &= check("(n1,n2,n3) for (0,3,1)", (1, -1, 0), (n1, n2, n3))
allok &= check("back to (T,U,V)", (0, 3, 1), (n1 + n2 + n3, n1 - 2 * n2 + n3, n1 - n3))
allok &= check("(0,3,0) is not a lattice point", False, ((s13 + 0) / 2).denominator == 1)
th, Vp = 0.37, 5
lhs = 0.5 * (math.sin(th * (Vp + 1)) + math.sin(th * (Vp - 1)))
print(f"{'ok  ' if abs(lhs - math.sin(th*Vp)*math.cos(th)) < 1e-15 else 'FAIL'} sine average at theta=0.37, V=5:"
      f" {lhs:.15f} vs {math.sin(th*Vp)*math.cos(th):.15f}")
# tail bound: s = a/(32L) in exp(16 L s^2 - s a) gives exp(-a^2/(64L))
a_t, Lt = Fr(3), Fr(7); st = a_t / (32 * Lt)
allok &= check("tail exponent at s=a/(32L), n=8L", -a_t**2 / (64 * Lt), 2 * (8 * Lt) * st**2 - st * a_t)
print("ALL OK" if allok else "SOME CHECK FAILED")
