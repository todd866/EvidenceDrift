import Std
namespace Skippers

-- Each ordered pair gives two nonnegative census counts.
abbrev Pair := Nat × Nat
def gap (p : Pair) : Int := (p.1 : Int) - p.2
def pos (p : Pair) : Int := if gap p > 0 then 1 else 0
def neg (p : Pair) : Int := if gap p < 0 then 1 else 0
def total (f : Pair → Int) (xs : List Pair) := (xs.map f).sum

theorem square (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hh : 0 ≤ -x := by omega
    simpa only [Int.neg_mul, Int.mul_neg, Int.neg_neg] using Int.mul_nonneg hh hh

theorem lower (p : Pair) :
    12 * gap p ≤ gap p * gap p + 36 * pos p := by
  unfold pos
  split
  · have h := square (gap p - 6)
    simp only [Int.sub_mul, Int.mul_sub] at h
    omega
  · have := square (gap p)
    omega

theorem reverseBound (p : Pair) :
    8 * gap p + 25 * neg p ≤ gap p * gap p + 16 := by
  have := square (gap p)
  unfold neg
  split
  · have h : gap p ≠ 0 := by omega
    have hh := Int.mul_ne_zero h h
    omega
  · have h := square (gap p - 4)
    simp only [Int.sub_mul, Int.mul_sub] at h
    omega

theorem contrasts (xs : List Pair) :
    12 * total gap xs ≤ total (fun p => gap p * gap p) xs + 36 * total pos xs ∧
    8 * total gap xs + 25 * total neg xs ≤
      total (fun p => gap p * gap p) xs + 16 * (xs.length : Int) := by
  induction xs with
  | nil => simp [total]
  | cons p xs ih =>
    have := lower p
    have h := reverseBound p
    simp [total] at ih ⊢
    omega

theorem bound (ys : List Pair) : total pos ys ≤ (ys.length : Int) := by
  induction ys with
  | nil => simp [total]
  | cons a ys hy =>
    have ha : pos a ≤ 1 := by unfold pos; split <;> omega
    simp [total] at hy ⊢
    omega

theorem notAll (xs : List Pair)
    (all : total pos xs = (xs.length : Int)) :
    total (fun p => (p.2 : Int)) xs ≤ total (fun p => (p.2 : Int) * gap p) xs := by
  induction xs with
  | nil => simp [total]
  | cons p xs ih =>
    have hx := bound xs
    have hp : pos p ≤ 1 := by unfold pos; split <;> omega
    simp [total] at all hx ih ⊢
    have h : pos p = 1 := by omega
    have hd : 1 ≤ gap p := by unfold pos at h; split at h <;> omega
    have hm := Int.mul_le_mul_of_nonneg_left hd (Int.natCast_nonneg p.2)
    simp at hm
    omega

theorem limits (xs : List Pair) (n : xs.length = 17)
    (s : total gap xs = 33) (q : total (fun p => gap p * gap p) xs ≤ 189)
    (y : total (fun p => (p.2 : Int)) xs = 20)
    (cross : total (fun p => (p.2 : Int) * gap p) xs ≤ 16) :
    6 ≤ total pos xs ∧ total pos xs ≤ 16 ∧ total neg xs ≤ 7 := by
  have h := contrasts xs
  have hh := notAll xs
  have hpos := bound xs
  omega
end Skippers
