# NLA-IE-24: RILU conditioning for the Neumann problem on smooth planar domains

Let Ω be a bounded connected planar domain with smooth boundary, and let A be the cut-cell finite-volume matrix of
the Neumann problem for the Laplacian at grid width h, cells in lexicographic order. Fix c > 0. Then relaxed
incomplete LU (RILU) with mixing ratio r = ch², and the perturbed modified incomplete LU preconditioner (perturbed
MILU) with ε = ch², have positive pivots for all small h, and every positive generalized eigenvalue of (A, M) lies
in [C⁻¹, Ch⁻¹], with C depending only on Ω and c: leaving out the zero eigenvalue of constants, the condition number
is O(h⁻¹). The proof is on paper; Lean checks its pivot algebra. On three cells that all touch, with unit weights,
RILU with r = 0, which is modified incomplete LU, has pivots 2, 1 and 0, the breakdown the Neumann zero eigenvalue
forces; r = 1/2 gives 2, 1.25 and 0.45. This answers problem IE-24 of OpenProblemsInNLA, posed by Park, Kim, Jung,
Euntaek Lee and Chohong Min and restated by Byungjoon Lee and Chohong Min; the catalog already recorded positive
pivots and the lower bound, and Lee and Min had proved the O(h⁻¹) bound on rectangles.

## Status

| Part | State |
|---|---|
| Paper | final, 14 pages (`paper/preprint.tex`, SHA-256 `f47990ab…`). No human review. AI checks only; the last read this revision: [reviews/](reviews/README.md) |
| Lean statement, `lean/Challenge.lean` | two theorems; imports only Mathlib; the boundary check passes |
| Lean proof | partial: the rows marked proved below, using only the three standard axioms; the main theorem is checked on paper only; [BLUEPRINT.md](BLUEPRINT.md) maps each paper step |

| Paper | Lean file | Proof |
|---|---|---|
| Lemma 3.1, Pivot recurrence | `lean/Proof/PivotRecurrence.lean` | proved |
| Lemma 3.2, Grid pivots and depth | none | paper only |
| Lemma 3.3, Energy identity | none | paper only |
| Lemma 4.1, Short inward paths | none | paper only |
| Lemma 4.2, Mass and Poincaré | none | paper only |
| Lemma 5.1, Localization | none | paper only |
| Lemma 5.2, Interior and inflow | none | paper only |
| Lemma 6.1, Slack fraction at outflow | none | paper only |
| Lemma 7.1, Thin-cell replacement | none | paper only |
| Lemma 8.1, Loss and boundary term | none | paper only |
| Theorem 1.2 | none | paper only |

Supporting facts have files of their own, listed in [BLUEPRINT.md](BLUEPRINT.md). The Lean states only Lemma 3.1, the
algebra of the RILU and perturbed MILU pivot recurrences over any symmetric nonnegative weights; the grid, the domain
and the eigenvalue bounds are not formalized.

## Main results

Stated in [lean/Challenge.lean](lean/Challenge.lean), namespace `NLA.IE24`; one line for each theorem Comparator checks.

- `rilu_pivot_recurrence`: for `N ≥ 2` cells with symmetric weights `w ≥ 0`, zero diagonal and positive row sums, `0 < r
  < 1`, and a branching path into every cell whose forward sum is zero, the RILU recurrence has a solution, and every
  solution has positive pivots, the slack transport identity `e p - s p = δ p + Σ w q p · λ q` and `0 ≤ λ p ≤ 1`.
- `pmilu_pivot_recurrence`: the same for perturbed MILU with `0 < ε`, where no branching condition is needed.

Cells are numbered from 0 in Lean and from 1 in the paper. Lean's division is total, so "every solution" includes
any that a zero pivot would allow; the theorems prove there are none.

## How to check it

`lean/Challenge.lean` is the only file to trust: 56 lines of Lean code (96 with comments) that define the two
recurrences and state the lemma. Everything else is checked by machine:

    lake exe cache get && lake build         # about 7 s for the project after the cache
    uv run scripts/check_boundary.py         # the one target, imports and axioms
    bash scripts/run_comparator.sh           # Comparator with NanoDa; Linux, or LOCAL=1 on macOS
    bash scripts/negative_control.sh         # must reject 0 ≤ r in place of 0 < r

Further checks, each described in its README: [scripts/checks/](scripts/checks/README.md).

## Verification

Each check on record, with its revision and date; full records in [verification/](verification/).

| Revision | Toolchain | Build | Boundary check | Comparator | Negative control | Date |
|---|---|---|---|---|---|---|
| 8964bbb | v4.37.0-rc1 | 2,111 jobs, 7 s; peak 1.7 GiB | passed; only the three standard axioms | Lean kernel and NanoDa: passed, 12 s; peak 1.9 GiB | baseline accepted; 0 ≤ r in place of 0 < r rejected, 20 s | 2026-12-22 |

No Lean source, Lake file, toolchain, Comparator configuration or check script has changed since 8964bbb, so its
runs cover every later commit.

## Novelty and audience

Before this proof the catalog listed IE-24 as partially resolved; it has not yet been submitted to the catalog.
The proof builds on the catalog's unnamed partial results for IE-24, cited in the paper; it makes no priority claim.
GPT 6.3 Astra constructs the proof. Claude Opus 5.5 checks the proof line by line in a combined preprint, then its
split into the paper and its companion, and their revision. GPT 6.1 Sol writes the paper and formalizes its pivot
lemma in Lean. The author directs the research, verification and exposition. The proof has not been examined in
depth by human experts; the novelty of its ideas has not been established. It has been checked by AI agents; see
[reviews/](reviews/README.md). The paper is for readers who know finite volumes, incomplete
factorizations and elliptic estimates.

## License

Apache-2.0; see [LICENSE](LICENSE).
