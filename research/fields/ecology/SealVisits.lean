import Std

theorem pooledSealBounds (seals other : Nat) (hu : seals + other = 15)
    (ho : other ≤ 10) : 5 ≤ seals ∧ seals ≤ 15 := by omega

-- Rates of 97 and 70 per 100 attempts.
-- h and b encode detection in thousandths. Both sides use a common scale.
theorem doubleOdds (d : Nat) (hd : d ≤ 1000) :
    2 * (100000 - 97*d) ≤ 100000 - 70*d ↔ 807 ≤ d := by omega

theorem reversal (h b : Nat) (hh : h ≤ 1000) (hb : b ≤ 1000) :
    100000 - 70*b < 100000 - 97*h ↔ 97*h < 70*b := by omega
