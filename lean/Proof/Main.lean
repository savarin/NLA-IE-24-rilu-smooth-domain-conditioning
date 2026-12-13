/-
Copyright (c) 2026 Ezzeri Esa. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Ezzeri Esa
-/

module

public import Proof.ExampleLemma

/-!
# Main theorem

Assembles the lemmas into the theorem that `Solution.lean` restates.

Placeholder: here the theorem is the example lemma itself.
-/

@[expose] public section

namespace Proof

/-- **Main theorem**, assembled from the lemmas. -/
theorem main_theorem : (1 : ℝ) + 1 = 2 :=
  example_lemma

end Proof
