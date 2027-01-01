-- Suppose x of seven apparent feeding benefits occurred with 1 or 2 platforms.
theorem exposureSwitch (x : Nat) (hx : x ≤ 7) :
    (352*x > 147*(7-x) ↔ 3 ≤ x) ∧
    (11*x > 14*(7-x) ↔ 4 ≤ x) := by omega

-- Standardised rates with common weights 71 and 143, clearing denominators.
-- a,b,c count calls with 1–2 platforms in the three occupied quantity bands.
-- d,e,f count calls with 5–6 platforms in their three occupied bands.
theorem necessaryConcentration (a b c d e f : Nat)
    (low : a+b+c = 14) (high : d+e+f = 2)
    (reverse : 71*b*77*13*66 + 143*c*58*13*66 ≤
               71*d*58*77*66 + 143*e*58*77*13) :
    6 ≤ a := by omega
