import Std

-- Calendar month lower bound in days. No single visits at four or more
-- calendar months can be inside the first twelve weeks.
theorem window (months days : Nat) (m : 4 ≤ months)
    (h : 28*months ≤ days) : 12*7 < days := by omega

-- For an interview-only outcome with at most one response per participant.
theorem interview (a b : Nat) (x : a ≤ 173) (y : b ≤ 171) :
    90 ≤ (218+216) - (a+b) := by omega

-- A service checklist cannot establish a reduction in total visits.
-- Two categories, collapsed to one, are compatible with either direction.
def breadth (a b : Nat) := min a 1 + min b 1
example : breadth 1 1 = 2 ∧ breadth 1 0 = 1 ∧ breadth 3 0 = 1 ∧
    1+0 < 1+1 ∧ 1+1 < 3+0 := by decide
