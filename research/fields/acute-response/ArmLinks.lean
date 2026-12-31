-- Sign convention and endpoint order cannot change inclusion of zero.
def straddles (l h : Int) : Prop := (l ≤ 0 ∧ 0 ≤ h) ∨ (h ≤ 0 ∧ 0 ≤ l)

theorem signInvariant (l h : Int) :
    straddles l h ↔ straddles (-h) (-l) := by
  unfold straddles
  omega

theorem mixedSigns : straddles (-163) 104 ∧ ¬ straddles (-163) (-104) ∧
    straddles (-52) 7 ∧ ¬ straddles (-52) (-7) ∧
    straddles (-25) 56 ∧ ¬ straddles 25 56 := by
  unfold straddles
  omega
