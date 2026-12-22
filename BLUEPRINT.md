# Blueprint

The formalization covers only **Pivot recurrence**, `lem:pivot-recurrence`, in the IE-24 paper.
The Lean was written against revision `8dce84fa…` of the paper; in `paper/preprint.tex` only the lemma's wording has
changed, not its statement.

## Target

For symmetric nonnegative real weights with zero diagonal, positive row sums and at least two
ordered vertices, the pivot recurrence has a solution. Every solution has positive pivots, obeys
`k_p = δ_p + Σ_{q→p} w_qp λ_q`, and satisfies `0 ≤ λ_p ≤ 1`, where `k_p = e_p - s_p` and
`λ_p = k_p / e_p`. Perturbed MILU assumes `ε > 0` and leaves the first pivot unperturbed.
RILU assumes `0 < r < 1` and, at every sink, exactly the paper's increasing path from a branch:
`m ≥ 1`, positive edges `q₀ < ... < q_m = p`, and a second forward neighbor of `q₀` distinct from `q₁`.

## Proof route

Construct the pivots by recursion over the index. The perturbed MILU induction shows that every solution
has positive pivots covering its forward sums. Subtract the forward sum from the recurrence,
partition the row using the zero diagonal, and cancel each earlier positive denominator. This
gives the slack transport identity; nonnegative slack and forward sums give both bounds on `λ`.
For RILU, strengthen the induction: slack is strictly positive at every vertex with a branching
ancestor. The first branch edge creates a strictly positive source term, and subsequent edges
propagate it. The sink hypothesis supplies this witness wherever the forward sum vanishes.

## Key lemmas

| Paper | Lean file | Declaration | Status |
|---|---|---|---|
| Pivot recurrence: perturbed MILU | `lean/Proof/PivotRecurrence.lean` | `Proof.pmilu_pivot_recurrence` | kernel checked |
| Pivot recurrence: RILU | `lean/Proof/PivotRecurrence.lean` | `Proof.rilu_pivot_recurrence` | kernel checked |
| Boundary statement | `lean/Challenge.lean`, `lean/Solution.lean` | `NLA.IE24.pmilu_pivot_recurrence` and `NLA.IE24.rilu_pivot_recurrence` | kernel checked in Solution |
| Supporting definitions and recursive construction | `lean/Proof/Defs.lean` | `pmiluPivot`, `pmiluPivot_recurrence`, `riluPivot`, `riluPivot_recurrence` (namespace `Proof`) | kernel checked |
| Supporting row split and first vertex | `lean/Proof/PivotRecurrence.lean` | `Proof.row_split`, `Proof.predecessors_first` | kernel checked |
| Supporting perturbed MILU induction | `lean/Proof/PivotRecurrence.lean` | `Proof.pmilu_positive` | kernel checked |
| Supporting forward-weight estimates | `lean/Proof/PivotRecurrence.lean` | `Proof.forward_weight_le`, `Proof.forward_two_le` | kernel checked |
| Supporting RILU algebra and induction | `lean/Proof/PivotRecurrence.lean` | `Proof.rilu_transport`, `Proof.rilu_positive` | kernel checked |
| Supporting path conversion | `lean/Proof/PivotRecurrence.lean` | `Proof.BranchingReach`, `Proof.branchingReach_of_path` | kernel checked |
| Theorem 1.2 (condition numbers) (`thm:main`) | — | — | paper only |
| Grid pivots and depth (`lem:pivots`) | — | — | paper only |
| Energy identity (`lem:energy`) | — | — | paper only |
| Short inward paths (`lem:paths`) | — | — | paper only |
| Mass and Poincaré (`lem:mass`) | — | — | paper only |
| Localization (`lem:local`) | — | — | paper only |
| Interior and inflow (`lem:inflow`) | — | — | paper only |
| Outflow slack (`lem:outflow`) | — | — | paper only |
| Thin-cell replacement (`lem:thin`) | — | — | paper only |
| Loss and boundary term (`lem:loss`) | — | — | paper only |

## Pitfalls

- `Fin N` uses indices `0,...,N-1` for the paper's `1,...,N`. Thus `p.val = 0` is the first pivot.
- Lean division is total. Positivity is a conclusion for every algebraic solution, with no assumed
  nonzero pivots. Cancellation uses only earlier pivots after the induction proves them positive.
- Positive predecessors are filtered exactly as in the recurrence. Symmetry converts `w_pq` to
  `w_qp` in the transport sum; the diagonal hypothesis is used in the exact row partition.
- The Challenge keeps one intentional hole per selected theorem; Solution and Proof have none.
- The perturbed MILU recursive construction and positivity induction adapt the earlier IE-25 Lean draft.
- The statement uses the paper's explicit `Fin (m+1)` path. Only the supporting induction uses
  reflexive transitive closure for its tail; `branchingReach_of_path` checks that conversion.
- The positivity argument needs fewer assumptions than the paper; all paper hypotheses remain
  in the selected statement, including `N ≥ 2`, positive row sums, and `r < 1`.

## Code mapping

`Challenge` imports Mathlib only and defines every problem-specific term inline.
`Solution` repeats those definitions and statements, then applies `Proof.PivotRecurrence` through
`Proof`. `Proof.Defs` contains the recursive construction. No other paper result is formalized.
