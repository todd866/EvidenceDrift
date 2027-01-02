import Std

-- Ranks on a common integer scale. If either pairing stays inside a
-- tolerance at both ends, the sorted pairing does too.
def closeEnds (a b k : Int) : Prop := a - b < k ∧ b - a < k

theorem orderedEnds (a b c d k : Int) (ha : a ≤ b) (hc : c ≤ d)
    (h : (closeEnds a c k ∧ closeEnds b d k) ∨
         (closeEnds a d k ∧ closeEnds b c k)) :
    closeEnds a c k ∧ closeEnds b d k := by
  unfold closeEnds at *
  omega

theorem inventory : 102 + 27 + 5 + 2 = 136 ∧
    102 + 27*2 + 5*3 + 2*4 = 179 ∧ 27 + 5 + 2 = 34 := by decide

-- Conservative bounds from the rounded specimen O ranks, thousandths.
theorem separated (x y : Int) (hx : 943 ≤ x) (hy : y ≤ 292) :
    650 < x - y := by omega
