import Std

namespace Trippd

-- Inclusive half-point boundaries allow either convention at ties.
def agrees (k pct n : Nat) : Prop :=
  k ≤ n ∧ (2*pct - 1)*n ≤ 200*k ∧ 200*k ≤ (2*pct + 1)*n

theorem excess (total married other : Nat)
    (h : agrees 98 45 total) (m : agrees 44 50 married)
    (o : agrees 54 29 other) : total + 52 ≤ married + other := by
  unfold agrees at *
  omega

theorem control (n : Nat) (h : agrees 60 35 n) : 170 ≤ n ∧ n ≤ 173 := by
  unfold agrees at h
  omega

theorem review : ¬ agrees 60 35 178 := by unfold agrees; omega

theorem direction (i c : Nat) (a : agrees 98 45 i) (b : agrees 60 35 c) :
    60*i < 98*c := by
  unfold agrees at *
  omega
end Trippd
