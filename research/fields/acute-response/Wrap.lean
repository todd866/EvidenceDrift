import Std

-- Absolute coefficient b and SE s in arbitrary common units (u = one unit).
-- With .24 and .20 rounded to hundredths, even 1.26 is out of reach.
theorem agency (b s u : Nat) (pos : 0 < u)
    (beta : 1000*b ≤ 245*u) (se : 195*u ≤ 1000*s) :
    100*b < 126*s := by omega

-- A positive estimate .40 divided by an alleged SE 2.37 cannot reach .18.
theorem hope (b s u : Nat) (pos : 0 < u)
    (beta : 1000*b ≤ 405*u) (se : 2365*u ≤ 1000*s) :
    100*b < 18*s := by omega

-- Three papers from a single allocation add no independent randomizations.
-- The 519 analyzed cases comprise 125 depressive diagnoses, 369 known
-- other diagnoses and 25 without a reported category.
theorem depression_ceiling (unknown : Nat) (h : unknown ≤ 25) :
    100*(125+unknown) < 29*519 := by omega
