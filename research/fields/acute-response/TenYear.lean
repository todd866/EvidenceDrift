import Std

-- Missing strata are disjoint: symptom successes without and with extra care.
def feasible (s t l u : Nat) : Prop := s+t ≤ 48 ∧ l+u ≤ 43
def rankFlip (s t l u : Nat) : Prop :=
  (23+s)*128 > (44+l)*97 ∧ (31+s+t)*128 < (60+l+u)*97

theorem opposite_rank : ∃ s t l u, feasible s t l u ∧ rankFlip s t l u := by
  exact ⟨26,4,20,4,by unfold feasible rankFlip; decide⟩

-- Exact region for this direction of reversal under the same completion.
theorem region (s t l u : Nat) :
    rankFlip s t l u ↔ 128*s > 1324 + 97*l ∧ 128*(s+t) < 1852 + 97*(l+u) := by
  unfold rankFlip
  omega

-- A mixed short arm of 198 includes only 101 assigned to short psychodynamic.
-- Given a binary total k, the remainder can be assigned to solution.
theorem short_bounds (k p : Nat) :
    (∃ f : Nat, f ≤ 97 ∧ p ≤ 101 ∧ p+f = k) ↔
    (k-97 ≤ p ∧ p ≤ min k 101) := by
  constructor
  · rintro ⟨f, hf, hp, hk⟩
    omega
  · intro h
    exact ⟨k-p, by omega, by omega, by omega⟩
