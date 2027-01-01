namespace SeverityBands
-- i = ideation-only weight, b = behaviour weight, both scaled to integers.
-- Positive means a larger crude score on active treatment.
def diff (a h n c g m i b : Int) := (a*i+h*b)*m - (c*i+g*b)*n

theorem invariant (i b : Int) (hi : 0 < i) (hb : i ≤ b) :
    0 < diff 32 32 4780 13 8 2621 i b ∧
    diff 58 27 12479 37 17 6813 i b < 0 ∧
    diff 8 1 2663 8 4 1595 i b < 0 ∧
    diff 3 0 1244 9 3 790 i b < 0 := by
  unfold diff
  omega

theorem crossings (i b : Int) :
    (0 < diff 53 21 14002 37 11 7564 i b ↔ 58591*i < 2411*b) ∧
    (0 < diff 44 16 9805 30 4 5074 i b ↔ 35447*i < 20982*b) ∧
    (0 < diff 14 5 5045 14 2 2675 i b ↔ 2212*i < 219*b) := by
  unfold diff
  omega

theorem sensitivity :
    diff 44 16 9805 30 4 5074 1 1 < 0 ∧
    0 < diff 44 16 9805 30 4 5074 1 2 ∧
    diff 44 16 9805 30 5 5074 1 2 < 0 := by decide
end SeverityBands
