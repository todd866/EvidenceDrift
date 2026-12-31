import Std
namespace CgiScale

-- m/q is a candidate raw mean in the envelope of either rounding interval.
-- Each integer rating must lie at least 0.24 away from it.
def gap (m q x : Nat) := 100 * ((x*q - m) + (m - x*q))

theorem separated (m q x : Nat) (lo : 256*q ≤ 100*m)
    (hi : 100*m ≤ 276*q) : 24*q ≤ gap m q x := by
  unfold gap
  by_cases h : x ≤ 2
  · have := Nat.mul_le_mul_right q h
    omega
  · have := Nat.mul_le_mul_right q (show 3 ≤ x by omega)
    omega

def ss (m q : Nat) (xs : List Nat) :=
  (xs.map fun x => gap m q x * gap m q x).sum

theorem sample_bound (m q : Nat) (xs : List Nat)
    (lo : 256*q ≤ 100*m) (hi : 100*m ≤ 276*q) :
    xs.length * ((24*q)*(24*q)) ≤ ss m q xs := by
  induction xs with
  | nil => simp [ss]
  | cons x xs ih =>
    have h := separated m q x lo hi
    have hx := Nat.mul_le_mul h h
    rw [List.length_cons, Nat.succ_mul, Nat.add_comm]
    exact Nat.add_le_add hx ih
end CgiScale
