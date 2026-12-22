"""Check the two computations added by C102 (findings 16 and 17), in exact arithmetic.

Unit-weight three-cell chain 1-2-3, perturbed MILU at eps = 1/2, first pivot unperturbed.
Run: python3 c102_numbers.py
"""
from fractions import Fraction as Fr

eps = Fr(1, 2)
w = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
n = 3
a = [sum(r) for r in w]
s = [sum(w[p][q] for q in range(p + 1, n)) for p in range(n)]
e = []
for p in range(n):
    e.append(Fr(a[0]) if p == 0 else (1 + eps) * a[p] - sum(Fr(w[p][q]) / e[q] * s[q] for q in range(p) if w[p][q]))
A = [[a[p] if p == q else -w[p][q] for q in range(n)] for p in range(n)]
EL0 = [[e[p] if p == q else (A[p][q] if q < p else 0) for q in range(n)] for p in range(n)]   # E + L0
ELT = [[EL0[q][p] if p != q else e[p] for q in range(n)] for p in range(n)]                  # E + L0^T
mat = lambda X, v: [sum(X[p][q] * v[q] for q in range(n)) for p in range(n)]
one = [Fr(1)] * n
k = [e[p] - s[p] for p in range(n)]
lam = [k[p] / e[p] for p in range(n)]
delta = [Fr(0)] + [eps * a[p] for p in range(1, n)]

f17 = mat(ELT, one)
print("e =", e, " s =", s)
print("F17: (E+L0^T)1 =", f17, "| e - s =", k, "|", "ok" if f17 == k == [0, 1, 1] else "FAIL")
calM = sum(x * x / e[p] for p, x in enumerate(f17))
print("F17: M(1) = sum (e_p - s_p)^2 / e_p =", calM, "|", "ok" if calM == Fr(3, 2) else "FAIL")
inner = [x / e[p] for p, x in enumerate(f17)]
print("F16: E^-1 (E+L0^T) 1 =", inner, "| lambda =", lam, "|", "ok" if inner == lam else "FAIL")
M1 = mat(EL0, inner)
terms = [e[0] * lam[0], e[1] * lam[1] - w[1][0] * lam[0], e[2] * lam[2] - w[2][1] * lam[1]]
print("F16: (E+L0) lambda =", M1, "| paper's terms (0, 2*1/2, 1-1/2) =", [0, 2 * Fr(1, 2), 1 - Fr(1, 2)],
      "| delta =", delta, "|", "ok" if M1 == terms == delta == [0, 1, Fr(1, 2)] else "FAIL")
M = [[sum(EL0[p][r] * ELT[r][q] / e[r] for r in range(n)) for q in range(n)] for p in range(n)]
print("F16: row sums of M from the full matrix =", [sum(r) for r in M], "|",
      "ok" if [sum(r) for r in M] == delta else "FAIL")
