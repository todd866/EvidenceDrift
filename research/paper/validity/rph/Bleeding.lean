namespace Bleeding

-- DNG fraction at least the comparator fraction, over fixed treated totals.
def noAdvantage (events missingD missingR : Int) : Prop :=
  (events + missingD) * 288 ≥ (171 + missingR) * 716

theorem printed (x y : Int) (hx : x ≤ 142) (hy : 0 ≤ y) :
    ¬ noAdvantage 280 x y := by
  unfold noAdvantage
  omega

theorem regulatory (x y : Int) (hx : x ≤ 142) (hy : 0 ≤ y) :
    noAdvantage 290 x y ↔
      (y = 0 ∧ x ≥ 136) ∨ (y = 1 ∧ x ≥ 138) ∨ (y = 2 ∧ x ≥ 141) := by
  unfold noAdvantage
  omega

-- Even the smallest completed point contrast exceeds minus nine points.
-- This says nothing about a confidence bound.
theorem point_floor (x y : Int) (hx : x ≤ 142) (hy : 0 ≤ y) :
    100 * ((171 + y) * 716 - (290 + x) * 288) > -9 * 716 * 288 := by
  omega

end Bleeding
