namespace Pooling

-- Both intervention arms are disjoint. Both comparisons use the same controls.
theorem duplicated (a b c : Nat) : (a+c)+(b+c) = (a+b+c)+c := by omega

theorem year : (8294+11545) - 210 = 19629 ∧ 16+13 = 29 ∧ 112+108 = 220 := by decide

-- Assuming no false positives and complete case detection after implementation,
-- how many historical cases would be needed for the rate to catch up?
theorem incidence (missed : Nat) :
    22*154 ≤ (3+missed)*168 ↔ 18 ≤ missed := by omega

-- The number 2000 matches only the control column of the full delirium plot.
theorem counts : 2220+2000 = 4220 ∧ 4220-168-154 = 3898 ∧ 3898 ≠ 2000 := by decide

end Pooling
