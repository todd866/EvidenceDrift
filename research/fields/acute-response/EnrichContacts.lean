import Std

-- Distances in units of 1/16300 contact from a mean in [7.05,7.15].
-- Allow quartiles displayed as 1 and 14 to be rounded to whole units.
def ss (m : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (m - x)^2 + (x - m)^2 + ss m xs

def low : List Nat → Nat
  | [] => 0
  | x :: xs => (if x ≤ 24450 then 1 else 0) + low xs
def high : List Nat → Nat
  | [] => 0
  | x :: xs => (if 220050 ≤ x then 1 else 0) + high xs

theorem tail_cost (xs : List Nat) (m : Nat) (a : 114915 ≤ m) (b : m ≤ 116545) :
    90465^2 * low xs + 103505^2 * high xs ≤ ss m xs := by
  induction xs with
  | nil => simp [low, high, ss]
  | cons x xs ih =>
    have l : 90465^2 * (if x ≤ 24450 then 1 else 0) ≤ (m - x)^2 := by
      split
      · simp only [Nat.mul_one]; exact Nat.pow_le_pow_left (by omega) 2
      · simp
    have h : 103505^2 * (if 220050 ≤ x then 1 else 0) ≤ (x - m)^2 := by
      split
      · simp only [Nat.mul_one]; exact Nat.pow_le_pow_left (by omega) 2
      · simp
    simp only [low, high, ss, Nat.mul_add]
    rw [Nat.add_add_add_comm]
    exact Nat.add_le_add (Nat.add_le_add l h) ih

theorem impossible (xs : List Nat) (m : Nat) (a : 114915 ≤ m) (b : m ≤ 116545)
    (l : 40 ≤ low xs) (h : 40 ≤ high xs)
    (sd : ss m xs ≤ 163 * 66015^2) : False := by
  have := tail_cost xs m a b
  omega
