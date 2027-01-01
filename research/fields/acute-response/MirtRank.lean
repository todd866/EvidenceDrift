import Std

namespace MirtRank

-- Units are 0.001 item points. Rows: SSRI comparator, placebo comparator.
-- Columns: mood or guilt, then weight loss.
theorem mood (a b c d : Rat)
    (ha : -47 ≤ a) (ha' : a ≤ 261) (hb : b ≤ -156)
    (hc : c ≤ -58) (hd : -163 ≤ d) (hd' : d ≤ 18) :
    a*d - b*c ≤ -1387 := by
  have h := Rat.mul_nonneg (show 0 ≤ -b-156 by grind) (show 0 ≤ -c by grind)
  by_cases sign : d ≤ 0
  · have j := Rat.mul_nonneg (show 0 ≤ a+47 by grind) (show 0 ≤ -d by grind)
    grind
  · have j := Rat.mul_nonneg (show 0 ≤ 261-a by grind) (show 0 ≤ d by grind)
    grind

theorem guilt (a b c d : Rat)
    (ha : -74 ≤ a) (ha' : a ≤ 149) (hb : b ≤ -156)
    (hc : c ≤ -91) (hd : -163 ≤ d) (hd' : d ≤ 18) :
    a*d - b*c ≤ -2134 := by
  have h := Rat.mul_nonneg (show 0 ≤ -b-156 by grind) (show 0 ≤ -c by grind)
  by_cases sign : d ≤ 0
  · have j := Rat.mul_nonneg (show 0 ≤ a+74 by grind) (show 0 ≤ -d by grind)
    grind
  · have j := Rat.mul_nonneg (show 0 ≤ 149-a by grind) (show 0 ≤ d by grind)
    grind

-- Wider family. Rows: SSRI carried forward, placebo at day 21 or 28.
theorem day21 (a b c d : Rat)
    (ha : -55 ≤ a) (ha' : a ≤ 269) (hb : b ≤ -151)
    (hc : c ≤ -69) (hd : -156 ≤ d) (hd' : d ≤ 24) :
    a*d - b*c ≤ -1839 := by
  have h := Rat.mul_nonneg (show 0 ≤ -b-151 by grind) (show 0 ≤ -c by grind)
  by_cases sign : d ≤ 0
  · have j := Rat.mul_nonneg (show 0 ≤ a+55 by grind) (show 0 ≤ -d by grind)
    grind
  · have j := Rat.mul_nonneg (show 0 ≤ 269-a by grind) (show 0 ≤ d by grind)
    grind

theorem day28 (a b c d : Rat)
    (ha : -55 ≤ a) (ha' : a ≤ 269) (hb : b ≤ -151)
    (hc : c ≤ -86) (hd : -235 ≤ d) (hd' : d ≤ 24) :
    a*d - b*c ≤ -61 := by
  have h := Rat.mul_nonneg (show 0 ≤ -b-151 by grind) (show 0 ≤ -c by grind)
  by_cases sign : d ≤ 0
  · have j := Rat.mul_nonneg (show 0 ≤ a+55 by grind) (show 0 ≤ -d by grind)
    grind
  · have j := Rat.mul_nonneg (show 0 ≤ 269-a by grind) (show 0 ≤ d by grind)
    grind

-- A shared linear symptom profile forces every two-column determinant to vanish.
theorem proportional (u v x y : Rat) :
    (u*x)*(v*y) - (u*y)*(v*x) = 0 := by grind

theorem excludes_profile (a b c d : Rat) (h : a*d - b*c < 0) :
    ¬ ∃ u v x y : Rat, a = u*x ∧ b = u*y ∧ c = v*x ∧ d = v*y := by
  rintro ⟨u,v,x,y,rfl,rfl,rfl,rfl⟩
  rw [proportional] at h
  grind

#print axioms day21
#print axioms day28
#print axioms mood
#print axioms guilt
#print axioms excludes_profile
end MirtRank
