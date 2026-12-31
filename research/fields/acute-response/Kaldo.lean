import Std
namespace Kaldo

-- p is in tenths of one percent. Include half-way ties on both sides.
def rounded (events p n : Nat) : Prop :=
  (2*p-1)*n ≤ 2000*events ∧ 2000*events ≤ (2*p+1)*n

theorem impossibleTotal (u i e : Nat)
    (a : rounded 7 37 u) (b : rounded 13 64 i) (c : rounded 15 75 e) :
    588 ≤ u+i+e ∧ u+i+e ≤ 596 ∧ u+i+e ≠ 539 := by
  unfold rounded at *
  omega

-- Cross-multiply PE/TAU risk. Even the union of the two denominator
-- readings puts the crude contrast above one, unlike Analysis 16.2.
theorem direction (u e : Nat)
    (h : (u = 168 ∧ e = 185) ∨ (rounded 7 37 u ∧ rounded 15 75 e)) :
    0 < e ∧ 0 < u ∧ 7*e < 15*u := by
  unfold rounded at *
  omega
end Kaldo
