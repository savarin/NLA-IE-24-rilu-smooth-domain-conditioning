/-
Copyright (c) 2026 Ezzeri Esa. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Ezzeri Esa
-/

module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.NormNum

/-!
# Example lemma

Lemma "Example lemma" of `paper/preprint.tex`, proved here: the file takes the lemma's name.

Placeholder: in a result repository, replace this file with one file per paper lemma.
-/

@[expose] public section

namespace Proof

/-- **Example lemma.** One plus one is two, in the real numbers. -/
theorem example_lemma : (1 : ℝ) + 1 = 2 := by
  norm_num

end Proof
