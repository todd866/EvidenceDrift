import Std

namespace CellDepth

-- Under a balanced random-intercept model, multiply the grand mean
-- variance by total cell count and a common integer variance scale.
def scaled (between withinVar depth : Nat) := between * depth + withinVar

theorem excess (b w m : Nat) :
    scaled b w (m+1) = scaled b w 1 + b*m := by
  simp [scaled, Nat.mul_add, Nat.add_comm, Nat.add_assoc, Nat.add_left_comm]

theorem strictly_worse (b w shallow deep : Nat)
    (hb : 0 < b) (h : shallow < deep) :
    scaled b w shallow < scaled b w deep :=
  Nat.add_lt_add_right (Nat.mul_lt_mul_of_pos_left h hb) w

theorem fixed_budget (b w n k m d : Nat)
    (hb : 0 < b) (hmore : n < k)
    (hm : 0 < m) (budget : n*d = k*m) :
    scaled b w m < scaled b w d := by
  apply strictly_worse b w m d hb
  have h : n*m < k*m := Nat.mul_lt_mul_of_pos_right hmore hm
  rw [← budget] at h
  exact Nat.lt_of_mul_lt_mul_left h

theorem independent (w m d : Nat) : scaled 0 w m = scaled 0 w d := by
  simp [scaled]

end CellDepth
