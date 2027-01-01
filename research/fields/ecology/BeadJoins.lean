-- If only four locations can be marked, a row with four marks
-- contributes to both two-location patterns under every shuffle.
theorem forcedOverlap (lip wall ventral dorsal : Nat)
    (l : lip ≤ 1) (w : wall ≤ 1) (v : ventral ≤ 1) (d : dorsal ≤ 1)
    (total : lip + wall + ventral + dorsal = 4) :
    lip + wall = 2 ∧ dorsal + ventral = 2 := by omega

theorem distinctShells (onlyA onlyB both : Nat)
    (a : onlyA + both = 4) (b : onlyB + both = 2)
    (overlap : both = 1) : onlyA + onlyB + both = 5 := by omega
