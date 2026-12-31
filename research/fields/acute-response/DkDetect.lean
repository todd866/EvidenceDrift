import Std

namespace DkDetect

def below : List Nat → Nat
  | [] => 0
  | x :: xs => (if x ≤ 20 then 1 else 0) + below xs

def energy : List Nat → Nat
  | [] => 0
  | x :: xs => (36 - x)^2 + (x - 36)^2 + energy xs

theorem count_bound (xs : List Nat) : 256 * below xs ≤ energy xs := by
  induction xs with
  | nil => simp [below, energy]
  | cons x xs ih =>
    simp only [below, energy]
    split
    · have h : 16 ≤ 36 - x := by omega
      have h2 : 16 * 16 ≤ (36 - x) * (36 - x) := Nat.mul_le_mul h h
      simp only [Nat.pow_two]
      omega
    · omega

-- The empirical variance plus squared displacement of the mean from 36
-- bounds the mean squared distance. The input uses units of 1/400.
theorem no_depression_band (xs : List Nat) (n : xs.length = 46)
    (moments : 400 * energy xs ≤ xs.length * (159^2 + 117^2)) :
    29 ≤ xs.length - below xs := by
  have h := count_bound xs
  rw [n] at moments
  change 400 * energy xs ≤ 1792620 at moments
  omega
end DkDetect
