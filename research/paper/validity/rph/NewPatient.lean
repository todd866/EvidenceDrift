namespace NewPatient

-- Differences are in tenths of a percentage point. No independence assumed.
theorem robust {observed omitted : Int} (m : Nat)
    (h : -(1000 * (m : Int)) ≤ omitted)
    (margin : 1000 * (m : Int) < observed) :
    0 < observed + omitted := by omega

-- A common disadvantage on omitted comparisons must exceed this total
-- for a positive observed sum to become negative.
theorem tipping {observed omitted : Int} :
    observed + omitted < 0 ↔ observed < -omitted := by omega
end NewPatient
