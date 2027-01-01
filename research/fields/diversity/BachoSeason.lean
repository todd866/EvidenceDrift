import Std

-- Temperatures and reported error widths in tenths of a degree Celsius.
example : (-34 : Int) - (-11) = -23 ∧ (34 : Int) - (-11) = 45 := by decide
example : (-34 : Int) + 25 < 0 ∧ (-34 : Int) + 25 ≥ (-11 : Int) - 33 := by decide

-- Zero denotes the birth month. Use only the nine postnatal rows.
def beforeFirst (m : Nat) : Prop :=
  m < 24 ∧ m < 18 ∧ m < 18 ∧ m < 48 ∧ m < 11 ∧ m < 5 ∧ m < 35 ∧ m < 12 ∧ m < 9

theorem sharedMonths (m : Nat) : beforeFirst m ↔ m < 5 := by
  unfold beforeFirst
  omega

-- At least one admissible choice for the month of the year is always
-- available for a bone with a first fusion age of 12 months or more.
theorem allMonths (m age : Nat) (month : m < 12) (late : 12 ≤ age) : m < age := by omega
