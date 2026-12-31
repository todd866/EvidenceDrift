import Std
-- Scores are expected event counts on a common denominator.
-- Choosing arm A over an equal lottery gains half the arm difference.
theorem crossover (ar br am bm : Int) (hr : br < ar) (hm : am < bm) :
    0 < 2*ar - (ar+br) ∧ 2*am - (am+bm) < 0 := by omega

-- No deterministic choice based on the same input can attain both strict maxima.
theorem no_common_choice (ar br am bm : Int) (hr : br < ar) (hm : am < bm)
    (chooseA : Bool) :
    ¬ ((if chooseA then ar else br) ≥ ar ∧ (if chooseA then am else bm) ≥ bm) := by
  cases chooseA <;> simp <;> omega
