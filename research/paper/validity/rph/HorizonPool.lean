namespace HorizonPool

-- Same observed first-transfer events, two populations. Cumulative outcomes
-- use the trial's assigned denominators and its own reported numerators.
theorem directions :
    382 * 594 > 369 * 576 ∧ 382 * 606 > 369 * 606 ∧
    468 * 606 < 496 * 606 ∧
    (496 - 369) = (468 - 382) + 41 := by decide

-- Intervals of Q rounding to 5.12 and ordinary I² rounding to 44.5%
-- cannot coincide for four independent contrasts. q denotes 1000 times Q.
theorem incompatible {q : Nat} (lo : 5115 ≤ q) (hi : q ≤ 5125) :
    2000 * (q - 3000) < 889 * q := by omega

end HorizonPool
