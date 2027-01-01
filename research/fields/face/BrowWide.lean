import Std

-- Each pair is (original, projected), with the rear statistic in units of 1e-8.
def experiments : List (Int × Int) :=
  [(1672137,2002587), (1372572,1425589), (1253982,1338381), (974466,928082)]

def delta (p : Int × Int) := p.2 - p.1

example : experiments.map delta = [330450,53017,84399,-46384] := by decide

-- Additive prediction for the paired change overshoots the decrease at
-- least fourfold even allowing one printed unit of error on each input.
theorem separate_extensions (s a b u : Int)
    (hs : 330448 ≤ s ∧ s ≤ 330452)
    (ha : 53015 ≤ a ∧ a ≤ 53019)
    (hb : 84397 ≤ b ∧ b ≤ 84401)
    (hu : -46386 ≤ u ∧ u ≤ -46382) :
    (0 < a ∧ 0 < b ∧ u < 0) ∧ (a + b - s < 4*u) := by omega
