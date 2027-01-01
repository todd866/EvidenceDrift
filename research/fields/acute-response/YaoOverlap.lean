import Std
namespace YaoOverlap

def ss (xs : List Nat) := (xs.map (fun x => x*x)).sum

theorem ss_le (xs : List Nat) : ss xs ≤ xs.sum * xs.sum := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons a xs ih =>
    change a*a + ss xs ≤ (a+xs.sum)*(a+xs.sum)
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    omega

/- Cancel the common records. At most one MVI-only record, padded
   with zero if empty, would leave a single x against the VI-only ys.
   Scale nonnegative rational measurements by 1000*k. -/
theorem at_least_two (x k : Nat) (ys : List Nat) (hk : 0 < k)
    (gap : ys.sum + 2497*k ≤ x)
    (spread : x*x ≤ ss ys + 3810801*(k*k)) : False := by
  have h := Nat.mul_le_mul gap gap
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_mul_mul_comm 2497 k 2497 k] at h
  have s := ss_le ys
  have p := Nat.mul_pos hk hk
  omega

theorem overlap_cap (shared onlyM : Nat)
    (total : shared + onlyM = 22) (lower : 2 ≤ onlyM) : shared ≤ 20 := by omega

end YaoOverlap
