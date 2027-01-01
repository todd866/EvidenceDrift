import Std

namespace StayResponse
-- x responders who exited, b total responders, d total exits.
-- For x feasible, the four cells are x, b-x, d-x and n+x-b-d.
def feasible (n b d x : Nat) : Prop :=
  x ≤ b ∧ x ≤ d ∧ b + d ≤ n + x

theorem ordered (n b d x : Nat) (h : feasible n b d x) :
    x * (n-d) ≤ (b-x) * d ↔ x*n ≤ b*d := by
  have hd : d ≤ n := by unfold feasible at h; omega
  rw [Nat.mul_sub, Nat.sub_mul]
  have hx := Nat.mul_le_mul_left x hd
  have hb := Nat.mul_le_mul_right d h.1
  omega

-- A = agomelatine and B = escitalopram. Compare retained response
-- on randomized denominators. Exit-response rates use all 20 and 23 exits.
def compatible (a b : Nat) : Prop :=
  feasible 164 134 20 a ∧ feasible 160 128 23 b ∧
  a ≤ 17 ∧ a*164 ≤ 134*20 ∧ b*160 ≤ 128*23

theorem minimumGap (a b : Nat) (h : compatible a b)
    (flip : (134-a)*160 < (128-b)*164) :
    23*a ≥ 20*b + 69 := by
  unfold compatible feasible at h
  have ha : a ≤ 134 := h.1.1
  have hb : b ≤ 128 := h.2.1.1
  have ea : 134-a+a = 134 := Nat.sub_add_cancel ha
  have eb : 128-b+b = 128 := Nat.sub_add_cancel hb
  have diff : a ≥ b+3 := by omega
  omega

theorem sharp :
    compatible 3 0 ∧ (134-3)*160 < (128-0)*164 ∧
    23*3 = 20*0 + 69 ∧ compatible 0 0 ∧ 134*160 > 128*164 := by
  unfold compatible feasible
  decide
end StayResponse
