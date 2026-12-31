import Std
namespace Window

-- Eligible patient, two distinct dates in the assessment window.
-- No ties or null scores. Only the second assessment is optional.
def credit (early late : Nat) (collectLate : Bool) : Nat :=
  if (if collectLate then late else early) < 5 then 1 else 0

theorem stopping (a b : Nat) (ha : a < 5) (hb : 5 ≤ b) :
    credit a b false = 1 ∧ credit a b true = 0 := by
  simp [credit, ha, Nat.not_lt.mpr hb]

-- Among n who initially score low, r would later score high.
-- Retesting all reveals those r. Stopping early always earns n.
theorem extraCredit (n r : Nat) (h : r ≤ n) : n - (n - r) = r := by omega

-- Even perfect knowledge of current observed outcomes does not order
-- complete-cohort threshold attainment when the gaps overlap enough.
-- a,b count recorded successes, x,y missing. Equal denominators.
theorem opposite (a b x y : Nat) (h : a < b) (gap : b < a + x) :
    ∃ p q p' q' : Nat, p ≤ x ∧ q ≤ y ∧ p' ≤ x ∧ q' ≤ y ∧
      a+p < b+q ∧ a+p' > b+q' := by
  exact ⟨0,0,x,0,by omega⟩
end Window
