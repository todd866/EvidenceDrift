namespace CatchTiming

def sustainable (a b : Nat) : Prop :=
  3 * (2*a + b) ≥ 17 ∧ 3 * (2*b + a) ≥ 17

theorem minimumVisits (a b : Nat) (h : sustainable a b) : 4 ≤ a+b := by
  unfold sustainable at h
  omega

theorem sharedSeven (a b c d : Nat) (capacity : a+b+c+d ≤ 7)
    (first : sustainable a b) (second : sustainable c d) : False := by
  have := minimumVisits a b first
  have := minimumVisits c d second
  omega

example : sustainable 4 3 := by unfold sustainable; decide
example : ¬ sustainable 3 1 := by unfold sustainable; decide

end CatchTiming
