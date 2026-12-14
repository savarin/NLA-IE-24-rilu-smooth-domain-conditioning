# math

<!-- In a result repository: the title names the question; then one paragraph states the theorem in words. -->
The template for publishing one result per repository. It carries a placeholder result, 1 + 1 = 2 in ℝ,
through every step: statement, proof, paper and checks. [TEMPLATE.md](TEMPLATE.md) explains the layout
and how to start a new result.

## Status

<!-- Paper row: say who checked it and point to reviews/ for the revision each check read; never credit
a check with a revision it did not read. Say "No human review" when true. -->
| Part | State |
|---|---|
| Paper | placeholder, two pages |
| Lean statement, `lean/Challenge.lean` | written; the boundary check passes |
| Lean proof | proved, using only the three standard axioms |

| Paper | Lean file | Proof |
|---|---|---|
| Lemma 2.1, Example lemma | `lean/Proof/ExampleLemma.lean` | proved |
| Theorem 1.2 | `lean/Solution.lean`, proved in `lean/Proof/Main.lean` | proved |

## Main results

- `Result.main_theorem`, stated in [lean/Challenge.lean](lean/Challenge.lean): 1 + 1 = 2 in ℝ.

## How to check it

`lean/Challenge.lean` is the only file to trust: a few lines saying what is proved. Everything else is
checked by machine:

    lake exe cache get && lake build
    python3 scripts/check_boundary.py
    bash scripts/negative_control.sh

## Verification

Each check on record, with its revision and date.
<!-- List only runs whose log is saved; give Palomar runs their run ID and UTC date. A commit cannot
cite its own Palomar run, so end with: "No Lean source, Lake file, toolchain, Comparator configuration
or check script has changed since <commit>, so its runs cover every later commit." -->

| Revision | Toolchain | Build | Boundary check | Negative control | Date |
|---|---|---|---|---|---|
| template before its first commit | v4.37.0-rc1 | 5 modules, 3.0 s | passed; axioms `Classical.choice`, `Quot.sound`, `propext` | baseline accepted; 1 + 1 = 3 rejected, 16 s | 2026-12-12 |
| template with TEMPLATE.md, before its commit | v4.37.0-rc1 | 1,775 jobs, 6.8 s | passed; axioms `Classical.choice`, `Quot.sound`, `propext` | baseline accepted; 1 + 1 = 3 rejected, 16 s | 2026-12-13 |

## Novelty and audience

In a result repository: what was searched and found; the AI disclosure, word for word as in
`formalization.yaml` and the paper; who has checked the proof (see reviews/); and who the result is for.

## License

Apache-2.0; see [LICENSE](LICENSE).
