/-
Copyright (c) 2026 Ezzeri Esa. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Ezzeri Esa
-/

module

public import Mathlib.Basic.Real.Basic

/-!
# One plus one is two (Challenge)

The statement alone. This is the only Lean file a reader has to trust, so it keeps three rules:
it imports only Mathlib, it defines inline every term it uses, and it leaves exactly one proof hole
for each theorem listed in `comparator.json`. (`scripts/check_boundary.py` counts every occurrence
of the hole's keyword in this file, comments included.)

Placeholder: replace this docstring and the statement below with the result.
-/

@[expose] public section

namespace Result

/-- **Main theorem.** One plus one is two, in the real numbers. -/
theorem main_theorem : (1 : ℝ) + 1 = 2 := by
  sorry

end Result
