-- Frequencies in millionths. Allow one unit either side of displayed values.
-- d,o denote steady arrivals, e,u denote a late pulse.
theorem diver_flow (d o e u : Nat)
    (hd : 357968 ≤ d ∧ d ≤ 357970) (ho : 302030 ≤ o ∧ o ≤ 302032)
    (he : 394751 ≤ e ∧ e ≤ 394753) (hu : 275832 ≤ u ∧ u ≤ 275834) :
    d + 9*o > e + 9*u ∧ d + o < e + u ∧
    41*d + 59*o > 41*e + 59*u ∧ 42*d + 58*o < 42*e + 58*u := by omega
