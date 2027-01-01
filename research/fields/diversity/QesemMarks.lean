import Std

theorem totals :
    0+1+2+17+35+41+55+59+62 + (0+1+1+22+48+59) = 403 ∧
    197+64+38 = 299 ∧ 299 < 403 := by decide

-- Cross-multiply the lower bound 38.208 for marks per bone late / early.
theorem ratio (early late : Nat) (he : 12 ≤ early) (hl : late ≤ 25) :
    4776 * (5 * late) ≤ 125 * (398 * early) := by omega

-- At cap 58, each of nine late groups needs one marked bone.
-- Each of the three groups over 58 needs at least one more.
theorem signAt58 (early late : Nat) (he : 12 ≤ early) (hl : late ≤ 25) :
    5 * late < 12 * early := by omega

theorem reversalAt59 : 10 * 12 < 5 * 25 := by decide
