namespace Noninferiority

-- Signed difference, larger outcomes preferred. All limits use one unit.
def clears (lo margin : Int) : Prop := -margin < lo

theorem compatible_both (lo hi margin : Int)
    (hm : 0 < margin) (hl : lo < -margin) (hh : 0 ≤ hi) :
    ¬ clears lo margin ∧
    (∃ x : Int, lo ≤ x ∧ x ≤ hi ∧ x < -margin) ∧
    (∃ y : Int, lo ≤ y ∧ y ≤ hi ∧ -margin < y) := by
  unfold clears
  exact ⟨by omega, ⟨lo,by omega⟩, ⟨0,by omega⟩⟩

theorem speed_cannot_change_margin (lo margin : Int) (faster : Prop)
    (h : ¬ clears lo margin) : ¬ (faster ∧ clears lo margin) :=
  fun both => h both.2

example : ¬ clears (-77) 50 := by unfold clears; omega

end Noninferiority
