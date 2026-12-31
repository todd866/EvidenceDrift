import Std
namespace LurJoint

-- a,b count symptom remitters outside the SDS classification in each arm.
-- Mismatches = symptoms only + function only, with 45 meeting both.
theorem reconstruct (a b : Nat) (ha : a ≤ 2) (hb : b ≤ 2)
    (agree : 159 + ((53-a-33)+8+(23-b-12)+6) = 204) :
    a = 0 ∧ b = 0 := by omega

-- At most 70 and 69 classified patients can also be in the total-score analysis.
theorem extra (i j : Nat) (hi : i ≤ 70) (hj : j ≤ 69) :
    (106-i)+(98-j) ≥ 65 := by omega

-- Sensitivity scenario only: 70 and 69 are subsets, labels fixed.
-- Keep all 12 placebo recoveries, remove x treated recoveries.
theorem boundary (x : Nat) (h : x ≤ 33) :
    (33-x)*69 < 12*70 ↔ x ≥ 21 := by omega

-- Week 6 and both later visits, within the 29 and 19 entrants.
-- Minimum overlap is zero in either arm.
theorem overlap : 8+5 ≤ 29 ∧ 1+2 ≤ 19 := by decide
end LurJoint
