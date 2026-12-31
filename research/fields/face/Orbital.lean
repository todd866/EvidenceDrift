import Std

-- Bronx aggregate counts. x assaults and y affected assaults with the
-- named wall fracture. Compare the assault rate with the pooled rate
-- in each stratum by cross multiplication. A strict excess also implies
-- a strict excess over the complement for any feasible table.
theorem wall_split (x y : Nat) (hx : x ≤ 121) (hy : y ≤ 35) :
    (95*y > 24*x ∨ 109*(35-y) > 17*(121-x)) ∧
    (51*y > 12*x ∨ 153*(35-y) > 29*(121-x)) ∧
    (143*y > 27*x ∨ 61*(35-y) > 14*(121-x)) ∧
    (20*y > 3*x ∨ 184*(35-y) > 38*(121-x)) := by
  omega

-- y affected assaults and z unaffected assaults with a roof fracture.
-- Bound numerator and denominator separately for the no-roof stratum.
theorem outside_roof (y z : Nat) (h : y ≤ 3) (hz : z ≤ 17) :
    32 ≤ 35-y ∧ 121-(y+z) ≤ 118 + (3-y) ∧
    118*(35-y) ≥ 32*(121-(y+z)) ∧
    66*(3+y) ≤ 6*(63+y+z) := by
  omega
