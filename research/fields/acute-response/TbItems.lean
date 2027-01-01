import Std
namespace TbItems

/- A signed item change is favourable when positive. Weights are in
   [lo, hi]. Rational weights admit a common integer scale. -/
def score (w : Nat → Int) : List (Nat × Int) → Int
  | [] => 0
  | (i, z) :: xs => w i * z + score w xs

def floorScore (lo hi : Int) : List (Nat × Int) → Int
  | [] => 0
  | (_, z) :: xs => min (lo*z) (hi*z) + floorScore lo hi xs

theorem bound (w : Nat → Int) (lo hi : Int)
    (limits : ∀ i, lo ≤ w i ∧ w i ≤ hi) (xs : List (Nat × Int)) :
    floorScore lo hi xs ≤ score w xs := by
  induction xs with
  | nil => exact Int.le_refl 0
  | cons pair xs ih =>
    obtain ⟨i,z⟩ := pair
    simp only [floorScore, score]
    apply Int.add_le_add _ ih
    by_cases h : 0 ≤ z
    · have := Int.mul_le_mul_of_nonneg_right (limits i).1 h
      omega
    · have := Int.mul_le_mul_of_nonpos_right (limits i).2 (show z ≤ 0 by omega)
      omega

theorem preserved (w : Nat → Int) (lo hi : Int)
    (limits : ∀ i, lo ≤ w i ∧ w i ≤ hi)
    (visits : List (List (List (Nat × Int))))
    (fixed : ∃ v ∈ visits, ∀ d ∈ v, 0 < floorScore lo hi d) :
    ∃ v ∈ visits, ∀ d ∈ v, 0 < score w d := by
  obtain ⟨v,hv,good⟩ := fixed
  exact ⟨v,hv,fun d hd => Int.lt_of_lt_of_le (good d hd) (bound w lo hi limits d)⟩

end TbItems
