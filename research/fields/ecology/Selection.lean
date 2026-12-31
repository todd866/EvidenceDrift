import Std
namespace Selection
-- 40/93 near and 40/246 farther had recorded occupational specialization.
-- x and y are unseen societies near shore, with and without specialization.
theorem coastalEnrichment (x y : Nat) (h : 40*y ≤ 53*x) :
    40*(93+x+y) ≤ (40+x)*93 := by omega

-- If both strata are incompletely sampled, even monotone selection in each
-- stratum does not identify the order. Equal numbers added in each stratum.
theorem twoHistories :
    (40+100)*(246+200) > (40+40)*(93+200) ∧
    (40+90)*(246+200) < (40+200)*(93+200) ∧
    90*93 ≥ 40*200 ∧ 40*246 ≥ 40*200 := by decide

-- Minimum unseen, all non-specialized, near-shore additions needed to
-- erase the contrast if the inland records are complete and fixed.
theorem boundary (y : Nat) : 40*246 ≤ 40*(93+y) ↔ 153 ≤ y := by omega
end Selection
