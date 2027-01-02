import Std

namespace MarkerPairs

-- Each element is an oriented case minus control score, in a common
-- integer unit. Include every cross-group pair. Count every tie as a miss.
def misses : List Int → Int
  | [] => 0
  | x :: xs => (if x ≤ 0 then 1 else 0) + misses xs

def energy (c : Int) : List Int → Int
  | [] => 0
  | x :: xs => (c-x)*(c-x) + energy c xs

theorem bound (c : Int) (hc : 0 ≤ c) (xs : List Int) :
    c*c*misses xs ≤ energy c xs := by
  induction xs with
  | nil => simp [misses, energy]
  | cons x xs ih =>
    simp only [misses, energy, Int.mul_add]
    apply Int.add_le_add _ ih
    split
    next h =>
      rw [Int.mul_one]
      exact Int.mul_le_mul (by omega) (by omega) hc (by omega)
    next h =>
      rw [Int.mul_zero]
      by_cases hx : 0 ≤ c-x
      · exact Int.mul_nonneg hx hx
      · have hh := Int.mul_nonneg (show 0 ≤ -(c-x) by omega) (show 0 ≤ -(c-x) by omega)
        rw [Int.neg_mul_neg] at hh
        exact hh

-- Conditional on the rounded moment envelopes derived in the note.
theorem song21 (xs : List Int) (n : xs.length = 86*86)
    (h : energy 1956 xs ≤ 7396*(463*463 + 313*313 + 176*176)) :
    1000*(7396-misses xs) > 910*xs.length := by
  have b := bound 1956 (by decide) xs
  omega

theorem song26b (xs : List Int) (n : xs.length = 86*86)
    (h : energy 714 xs ≤ 7396*(35*35 + 47*47 + 2*2)) :
    1000*(7396-misses xs) > 993*xs.length := by
  have b := bound 714 (by decide) xs
  omega

end MarkerPairs

#print axioms MarkerPairs.song21
#print axioms MarkerPairs.song26b
