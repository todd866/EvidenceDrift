import Std

-- Point estimates rounded to 1/100000, with one unit of slack each.
-- How much probability would have to move directly from VIN to ALT?
theorem flipBound (v a moved : Nat)
    (hv : 42773 ≤ v) (ha : a ≤ 36434)
    (flip : v ≤ a + 2 * moved) : 3170 ≤ moved := by omega

-- Even after allowing rounding, the early lead is less than half the pivot lead.
theorem smallerLead (v a w b : Nat)
    (hv : v ≤ 42775) (ha : 36432 ≤ a) (hw : 44291 ≤ w) (hb : b ≤ 29921) :
    2 * v + b < w + 2 * a := by omega
