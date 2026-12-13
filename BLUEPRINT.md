# Blueprint

The plan for the Lean proof, written before the proof. Each paper lemma maps to one Lean file.

## Target

Placeholder: the theorem in words, exactly as `lean/Challenge.lean` states it, with its source.

> One plus one is two, in the real numbers.

## Proof route

Placeholder: the argument in the paper's order, one paragraph per lemma.

**Example lemma.** 1 + 1 = 2 in ℝ, by arithmetic on numerals.

## Key lemmas

| Paper | Lean file | Declaration | Status |
|---|---|---|---|
| Lemma 2.1, *Example lemma* | `lean/Proof/ExampleLemma.lean` | `Proof.example_lemma` | proved |
| Theorem 1.2 | `lean/Proof/Main.lean` | `Proof.main_theorem` | proved |
| The statement | `lean/Challenge.lean`, restated in `lean/Solution.lean` | `Result.main_theorem` | proved |
| Shared definitions | `lean/Proof/Defs.lean` | none needed here | |

Facts that are not paper lemmas get rows too, marked "supporting" in the Paper column.

## Pitfalls

Placeholder: what went wrong or nearly did (a convention that differed from Mathlib's, a missing
result, a statement that said less than intended) and how it was fixed.

## Code mapping

    lean/Challenge.lean            the statement, Mathlib only
            │ restated word for word by
    lean/Solution.lean ──► lean/Proof.lean ──► Proof/Main.lean ──► Proof/ExampleLemma.lean
