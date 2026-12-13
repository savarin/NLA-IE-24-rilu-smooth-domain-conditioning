/-
Copyright (c) 2026 Ezzeri Esa. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Ezzeri Esa
-/

module

public import Proof

/-!
# One plus one is two (Solution)

Repeats `Challenge.lean` word for word, definitions included, and proves each theorem from the
proof library under `lean/Proof/`.
-/

@[expose] public section

namespace Result

/-- **Main theorem.** One plus one is two, in the real numbers. -/
theorem main_theorem : (1 : ℝ) + 1 = 2 :=
  Proof.main_theorem

end Result
