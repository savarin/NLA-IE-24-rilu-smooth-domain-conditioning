/-
Copyright (c) 2026 Ezzeri Esa. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Ezzeri Esa
-/

module

public import Proof.Defs
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.FieldSimp

/-! The paper's pivot recurrence lemma: existence, positivity and slack transport. -/

@[expose] public section

namespace Proof

open Finset
variable {N : ℕ}

/-- The earlier draft's induction: every pivot is positive and covers its forward sum. -/
theorem pmilu_positive (w : Fin N → Fin N → ℝ) (ε : ℝ)
    (hw : ∀ p q, 0 ≤ w p q) (ha : ∀ p, 0 < rowSum w p) (hε : 0 < ε)
    (e : Fin N → ℝ) (he : IsPMILUPivots w ε e) (p : Fin N) :
    0 < e p ∧ forwardSum w p ≤ e p := by
  induction p using WellFoundedLT.induction with
  | ind p ih =>
    have hs : 0 ≤ forwardSum w p := Finset.sum_nonneg fun s _ => hw p s
    have hrec := he p
    by_cases hp : p.val = 0
    · rw [ite_eq_left hp] at hrec
      have hsa : forwardSum w p ≤ rowSum w p :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) fun i _ _ => hw p i
      rw [hrec]
      exact ⟨ha p, hsa⟩
    · rw [ite_eq_right hp] at hrec
      have hterm : ∀ q ∈ predecessors w p,
          w p q / e q * forwardSum w q ≤ w p q := by
        intro q hq
        obtain ⟨heq, hsq⟩ := ih q (Finset.mem_filter.mp hq).2.1
        calc w p q / e q * forwardSum w q
            ≤ w p q / e q * e q := mul_le_mul_of_nonneg_left hsq (div_nonneg (hw p q) heq.le)
          _ = w p q := div_mul_cancel₀ (w p q) heq.ne'
      have hT := Finset.sum_le_sum hterm
      have hdisj : Disjoint (predecessors w p) (univ.filter (fun s => p < s)) :=
        Finset.disjoint_filter.mpr fun q _ h1 h2 => lt_asymm h1.1 h2
      have hU : (∑ q ∈ predecessors w p, w p q) + forwardSum w p ≤ rowSum w p := by
        rw [forwardSum, ← Finset.sum_union hdisj]
        exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) fun i _ _ => hw p i
      have hεa : 0 < ε * rowSum w p := mul_pos hε (ha p)
      have hexp : (1 + ε) * rowSum w p = rowSum w p + ε * rowSum w p := by ring
      constructor <;> linarith

/-- Zero diagonal partitions the row into its forward and positive backward sums. -/
theorem row_split (w : Fin N → Fin N → ℝ) (hw : ∀ p q, 0 ≤ w p q)
    (hdiag : ∀ p, w p p = 0) (p : Fin N) :
    rowSum w p = forwardSum w p + ∑ q ∈ predecessors w p, w p q := by
  simp only [rowSum, forwardSum, predecessors, Finset.sum_filter, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro q _
  by_cases hpq : p < q
  · simp [hpq, not_lt_of_gt hpq]
  · by_cases hqp : q < p
    · by_cases hwq : 0 < w p q
      · simp [hpq, hqp, hwq]
      · have hz : w p q = 0 := le_antisymm (le_of_not_gt hwq) (hw p q)
        simp [hpq, hqp, hz]
    · have heq : p = q := le_antisymm (le_of_not_gt hqp) (le_of_not_gt hpq)
      subst q
      simp [hdiag]

/-- At the first vertex there are no predecessors. -/
theorem predecessors_first (w : Fin N → Fin N → ℝ) (p : Fin N) (hp : p.val = 0) :
    predecessors w p = ∅ := by
  apply Finset.eq_empty_iff_forall_notMem.mpr
  intro q hq
  have h := Fin.lt_def.mp (Finset.mem_filter.mp hq).2.1
  simp [hp] at h

/-- **Pivot recurrence (PMILU).** Existence and the stated properties of every solution. -/
theorem pmilu_pivot_recurrence (N : ℕ) (_hN : 2 ≤ N)
    (w : Fin N → Fin N → ℝ) (ε : ℝ)
    (hsym : ∀ p q, w p q = w q p) (hw : ∀ p q, 0 ≤ w p q)
    (hdiag : ∀ p, w p p = 0) (ha : ∀ p, 0 < rowSum w p) (hε : 0 < ε) :
    (∃ e, IsPMILUPivots w ε e) ∧
    ∀ e, IsPMILUPivots w ε e → PivotProperties w (pmiluDelta w ε) e := by
  refine ⟨⟨pmiluPivot w ε, pmiluPivot_recurrence w ε⟩, ?_⟩
  intro e he p
  have hpos := pmilu_positive w ε hw ha hε e he
  have hep := (hpos p).1
  have hslack := (hpos p).2
  have hs : 0 ≤ forwardSum w p := Finset.sum_nonneg fun q _ => hw p q
  refine ⟨hep, ?_, div_nonneg (sub_nonneg.mpr hslack) hep.le,
    (div_le_one hep).mpr (sub_le_self _ hs)⟩
  have hrow := row_split w hw hdiag p
  have hrec := he p
  by_cases hp : p.val = 0
  · rw [ite_eq_left hp] at hrec
    simp only [pmiluDelta, hp, ite_eq_left, predecessors_first w p hp, Finset.sum_empty] at *
    linarith
  · rw [ite_eq_right hp] at hrec
    have hterm : ∀ q ∈ predecessors w p,
        w p q / e q * forwardSum w q +
          w q p * ((e q - forwardSum w q) / e q) = w p q := by
      intro q _
      rw [← hsym p q]
      field_simp [(hpos q).1.ne']
      ring
    have hsum := Finset.sum_congr rfl hterm
    rw [Finset.sum_add_distrib] at hsum
    simp only [pmiluDelta, hp, ite_false]
    linarith

/-- Every forward weight is at most its forward row sum. -/
theorem forward_weight_le (w : Fin N → Fin N → ℝ) (hw : ∀ p q, 0 ≤ w p q)
    (q p : Fin N) (hqp : q < p) : w q p ≤ forwardSum w q := by
  exact Finset.single_le_sum (fun j _ => hw q j) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hqp⟩)

/-- Two distinct forward weights are both included in s_q. -/
theorem forward_two_le (w : Fin N → Fin N → ℝ) (hw : ∀ p q, 0 ≤ w p q)
    (q p v : Fin N) (hqp : q < p) (hqv : q < v) (hvp : v ≠ p) :
    w q p + w q v ≤ forwardSum w q := by
  have hsub : {p, v} ⊆ univ.filter (fun j => q < j) := by
    intro j hj
    simp only [Finset.mem_insert, Finset.mem_singleton] at hj
    rcases hj with rfl | rfl <;> simp [hqp, hqv]
  have h := Finset.sum_le_sum_of_subset_of_nonneg hsub (fun i _ _ => hw q i)
  simpa [forwardSum, Finset.sum_pair hvp.symm] using h

/-- Subtracting s_p from RILU gives the transport equation. Only earlier pivots are divided by. -/
theorem rilu_transport (w : Fin N → Fin N → ℝ) (r : ℝ)
    (hsym : ∀ p q, w p q = w q p) (hw : ∀ p q, 0 ≤ w p q)
    (hdiag : ∀ p, w p p = 0) (e : Fin N → ℝ) (he : IsRILUPivots w r e)
    (p : Fin N) (hpre : ∀ q, q < p → 0 < e q) :
    e p - forwardSum w p = riluDelta w r e p +
      ∑ q ∈ predecessors w p, w q p * ((e q - forwardSum w q) / e q) := by
  have hrow := row_split w hw hdiag p
  have hrec := he p
  by_cases hp : p.val = 0
  · rw [ite_eq_left hp] at hrec
    simp only [riluDelta, predecessors_first w p hp, Finset.sum_empty, mul_zero] at *
    linarith
  · rw [ite_eq_right hp] at hrec
    have hterm : ∀ q ∈ predecessors w p,
        w p q / e q * (w p q + (1 - r) * (forwardSum w q - w p q)) +
          (r * (w p q * (forwardSum w q - w p q) / e q) +
            w q p * ((e q - forwardSum w q) / e q)) = w p q := by
      intro q hq
      rw [← hsym p q]
      field_simp [(hpre q (Finset.mem_filter.mp hq).2.1).ne']
      ring
    have hsum := Finset.sum_congr rfl hterm
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum] at hsum
    unfold riluDelta
    linarith

/-- Supporting form: the first branch edge followed by the remainder of its finite path. -/
def BranchingReach (w : Fin N → Fin N → ℝ) (p : Fin N) : Prop :=
  ∃ q₀ q₁ v, ForwardEdge w q₀ q₁ ∧ ForwardEdge w q₀ v ∧ v ≠ q₁ ∧
    Relation.ReflTransGen (ForwardEdge w) q₁ p

/-- An explicitly indexed path supplies the reachability witness used by the induction. -/
theorem branchingReach_of_path (w : Fin N → Fin N → ℝ) (p : Fin N)
    (h : HasBranchingPath w p) : BranchingReach w p := by
  obtain ⟨m, hm, q, hend, hsteps, v, hv, hne⟩ := h
  have hreach : ∀ (k : ℕ) (hk : 1 ≤ k) (hkm : k ≤ m),
      Relation.ReflTransGen (ForwardEdge w) (q ⟨1, Nat.succ_lt_succ hm⟩)
        (q ⟨k, Nat.lt_succ_of_le hkm⟩) := by
    intro k hk
    induction k, hk using Nat.le_induction with
    | base =>
      intro _
      exact Relation.ReflTransGen.refl
    | succ k hk ih =>
      intro hkm
      have hlt : k < m := Nat.lt_of_succ_le hkm
      exact (ih hlt.le).tail (hsteps ⟨k, hlt⟩)
  refine ⟨q 0, q ⟨1, Nat.succ_lt_succ hm⟩, v, hsteps ⟨0, hm⟩, hv, hne, ?_⟩
  rw [← hend]
  exact hreach m hm (le_refl m)

/-- RILU induction, strengthened to propagate strict slack from any branching ancestor. -/
theorem rilu_positive (w : Fin N → Fin N → ℝ) (r : ℝ)
    (hsym : ∀ p q, w p q = w q p) (hw : ∀ p q, 0 ≤ w p q)
    (hdiag : ∀ p, w p p = 0) (hr : 0 < r)
    (hbranch : ∀ p, forwardSum w p = 0 → BranchingReach w p)
    (e : Fin N → ℝ) (he : IsRILUPivots w r e) (p : Fin N) :
    0 < e p ∧ forwardSum w p ≤ e p ∧ (BranchingReach w p → forwardSum w p < e p) := by
  induction p using WellFoundedLT.induction with
  | ind p ih =>
    have hpre : ∀ q, q < p → 0 < e q := fun q hq => (ih q hq).1
    have htrans := rilu_transport w r hsym hw hdiag e he p hpre
    have hsource : ∀ q ∈ predecessors w p,
        0 ≤ w p q * (forwardSum w q - w p q) / e q := by
      intro q hq
      have hqp := (Finset.mem_filter.mp hq).2.1
      have hbound := forward_weight_le w hw q p hqp
      rw [← hsym p q] at hbound
      exact div_nonneg (mul_nonneg (hw p q) (sub_nonneg.mpr hbound)) (hpre q hqp).le
    have hdelta : 0 ≤ riluDelta w r e p :=
      mul_nonneg hr.le (Finset.sum_nonneg hsource)
    have hterms : ∀ q ∈ predecessors w p,
        0 ≤ w q p * ((e q - forwardSum w q) / e q) := by
      intro q hq
      have hqp := (Finset.mem_filter.mp hq).2.1
      exact mul_nonneg (hw q p)
        (div_nonneg (sub_nonneg.mpr (ih q hqp).2.1) (hpre q hqp).le)
    have hsum := Finset.sum_nonneg hterms
    have hk : 0 ≤ e p - forwardSum w p := by linarith
    have hseed : BranchingReach w p → forwardSum w p < e p := by
      rintro ⟨a, b, v, hab, hav, hvb, hpath⟩
      rcases hpath.cases_tail with hpb | ⟨c, hac, hcp⟩
      · subst b
        have hamem : a ∈ predecessors w p :=
          Finset.mem_filter.mpr ⟨Finset.mem_univ _, hab.1, by rw [hsym p a]; exact hab.2⟩
        have htwo := forward_two_le w hw a p v hab.1 hav.1 hvb
        have hgap : 0 < forwardSum w a - w p a := by rw [hsym p a]; linarith [hav.2]
        have htermpos : 0 < w p a * (forwardSum w a - w p a) / e a :=
          div_pos (mul_pos (by rw [hsym p a]; exact hab.2) hgap) (hpre a hab.1)
        have hle := Finset.single_le_sum hsource hamem
        have hdpos : 0 < riluDelta w r e p := mul_pos hr (lt_of_lt_of_le htermpos hle)
        linarith
      · have hcseed : BranchingReach w c := ⟨a, b, v, hab, hav, hvb, hac⟩
        have hck := (ih c hcp.1).2.2 hcseed
        have hcmem : c ∈ predecessors w p :=
          Finset.mem_filter.mpr ⟨Finset.mem_univ _, hcp.1, by rw [hsym p c]; exact hcp.2⟩
        have htermpos : 0 < w c p * ((e c - forwardSum w c) / e c) :=
          mul_pos hcp.2 (div_pos (sub_pos.mpr hck) (hpre c hcp.1))
        have hle := Finset.single_le_sum hterms hcmem
        linarith
    have hs : 0 ≤ forwardSum w p := Finset.sum_nonneg fun q _ => hw p q
    have hep : 0 < e p := by
      by_cases hz : forwardSum w p = 0
      · have h := hseed (hbranch p hz)
        linarith
      · have h := lt_of_le_of_ne hs (Ne.symm hz)
        linarith
    exact ⟨hep, by linarith, hseed⟩

/-- **Pivot recurrence (RILU).** The branching condition is imposed at every sink. -/
theorem rilu_pivot_recurrence (N : ℕ) (_hN : 2 ≤ N)
    (w : Fin N → Fin N → ℝ) (r : ℝ)
    (hsym : ∀ p q, w p q = w q p) (hw : ∀ p q, 0 ≤ w p q)
    (hdiag : ∀ p, w p p = 0) (_ha : ∀ p, 0 < rowSum w p)
    (hr : 0 < r) (_hr1 : r < 1)
    (hbranch : ∀ p, forwardSum w p = 0 → HasBranchingPath w p) :
    (∃ e, IsRILUPivots w r e) ∧
    ∀ e, IsRILUPivots w r e → PivotProperties w (riluDelta w r e) e := by
  refine ⟨⟨riluPivot w r, riluPivot_recurrence w r⟩, ?_⟩
  intro e he p
  have hpos := rilu_positive w r hsym hw hdiag hr
    (fun p hp => branchingReach_of_path w p (hbranch p hp)) e he
  have hep := (hpos p).1
  have hs : 0 ≤ forwardSum w p := Finset.sum_nonneg fun q _ => hw p q
  exact ⟨hep, rilu_transport w r hsym hw hdiag e he p (fun q _ => (hpos q).1),
    div_nonneg (sub_nonneg.mpr (hpos p).2.1) hep.le,
    (div_le_one hep).mpr (sub_le_self _ hs)⟩

end Proof
