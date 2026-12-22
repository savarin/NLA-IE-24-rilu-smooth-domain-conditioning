/-
Copyright (c) 2026 Ezzeri Esa. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Ezzeri Esa
-/

module

public import Proof
public import Mathlib.Logic.Relation

/-! The pivot recurrence statement, proved by the finite ordered induction. -/

@[expose] public section

noncomputable section

namespace NLA.IE24

open Finset

variable {N : ℕ}

/-- The full row sum a_p. -/
def rowSum (w : Fin N → Fin N → ℝ) (p : Fin N) : ℝ := ∑ q, w p q

/-- The forward sum s_p. Indices 0,...,N-1 represent the paper's 1,...,N. -/
def forwardSum (w : Fin N → Fin N → ℝ) (p : Fin N) : ℝ :=
  ∑ q ∈ univ.filter (fun q => p < q), w p q

/-- Positive-weight predecessors, exactly the neighbors used in the paper's sums. -/
def predecessors (w : Fin N → Fin N → ℝ) (p : Fin N) : Finset (Fin N) :=
  univ.filter (fun q => q < p ∧ 0 < w p q)

/-- PMILU, with the first pivot unperturbed. -/
def IsPMILUPivots (w : Fin N → Fin N → ℝ) (ε : ℝ) (e : Fin N → ℝ) : Prop :=
  ∀ p, e p = if p.val = 0 then rowSum w p
    else (1 + ε) * rowSum w p -
      ∑ q ∈ predecessors w p, w p q / e q * forwardSum w q

/-- The PMILU source δ_p. -/
def pmiluDelta (w : Fin N → Fin N → ℝ) (ε : ℝ) (p : Fin N) : ℝ :=
  if p.val = 0 then 0 else ε * rowSum w p

/-- Positive pivots, the slack transport identity, and both bounds on λ_p. -/
def PivotProperties (w : Fin N → Fin N → ℝ) (δ e : Fin N → ℝ) : Prop :=
  ∀ p, 0 < e p ∧
    e p - forwardSum w p = δ p +
      ∑ q ∈ predecessors w p, w q p * ((e q - forwardSum w q) / e q) ∧
    0 ≤ (e p - forwardSum w p) / e p ∧
    (e p - forwardSum w p) / e p ≤ 1


/-- A positive forward edge q → p. -/
def ForwardEdge (w : Fin N → Fin N → ℝ) (q p : Fin N) : Prop :=
  q < p ∧ 0 < w q p

/-- The paper's path q₀ < ... < q_m = p, with m ≥ 1 and an extra neighbor of q₀. -/
def HasBranchingPath (w : Fin N → Fin N → ℝ) (p : Fin N) : Prop :=
  ∃ (m : ℕ) (hm : 0 < m) (q : Fin (m + 1) → Fin N),
    q (Fin.last m) = p ∧
    (∀ i : Fin m, ForwardEdge w (q i.castSucc) (q i.succ)) ∧
    ∃ v, ForwardEdge w (q 0) v ∧ v ≠ q ⟨1, Nat.succ_lt_succ hm⟩

/-- RILU with the paper's bracket and its unperturbed first pivot. -/
def IsRILUPivots (w : Fin N → Fin N → ℝ) (r : ℝ) (e : Fin N → ℝ) : Prop :=
  ∀ p, e p = if p.val = 0 then rowSum w p
    else rowSum w p - ∑ q ∈ predecessors w p,
      w p q / e q * (w p q + (1 - r) * (forwardSum w q - w p q))

/-- The RILU source δ_p. -/
def riluDelta (w : Fin N → Fin N → ℝ) (r : ℝ) (e : Fin N → ℝ) (p : Fin N) : ℝ :=
  r * ∑ q ∈ predecessors w p, w p q * (forwardSum w q - w p q) / e q

/-- **Pivot recurrence (PMILU).** Existence and the stated properties of every solution. -/
theorem pmilu_pivot_recurrence (N : ℕ) (hN : 2 ≤ N)
    (w : Fin N → Fin N → ℝ) (ε : ℝ)
    (hsym : ∀ p q, w p q = w q p) (hw : ∀ p q, 0 ≤ w p q)
    (hdiag : ∀ p, w p p = 0) (ha : ∀ p, 0 < rowSum w p) (hε : 0 < ε) :
    (∃ e, IsPMILUPivots w ε e) ∧
    ∀ e, IsPMILUPivots w ε e → PivotProperties w (pmiluDelta w ε) e := by
  exact Proof.pmilu_pivot_recurrence N hN w ε hsym hw hdiag ha hε

/-- **Pivot recurrence (RILU).** The branching condition is imposed at every sink. -/
theorem rilu_pivot_recurrence (N : ℕ) (hN : 2 ≤ N)
    (w : Fin N → Fin N → ℝ) (r : ℝ)
    (hsym : ∀ p q, w p q = w q p) (hw : ∀ p q, 0 ≤ w p q)
    (hdiag : ∀ p, w p p = 0) (ha : ∀ p, 0 < rowSum w p)
    (hr : 0 < r) (hr1 : r < 1)
    (hbranch : ∀ p, forwardSum w p = 0 → HasBranchingPath w p) :
    (∃ e, IsRILUPivots w r e) ∧
    ∀ e, IsRILUPivots w r e → PivotProperties w (riluDelta w r e) e := by
  exact Proof.rilu_pivot_recurrence N hN w r hsym hw hdiag ha hr hr1 hbranch

end NLA.IE24
