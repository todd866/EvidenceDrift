namespace Schedule

inductive Interval | annual | halfYear
inductive Package | usual | extended
abbrev Response (Y : Type) := Interval → Package → Y

def observed {Y : Type} (f : Response Y) : Y × Y :=
  (f .annual .usual, f .annual .extended)

-- Fix both observed package outcomes, and freely complete both missing cells.
theorem freeHalfYear {Y : Type} (a b u v : Y) :
    ∃ f : Response Y, observed f = (a,b) ∧
      f .halfYear .usual = u ∧ f .halfYear .extended = v := by
  exact ⟨fun i p => match i,p with
    | .annual,.usual => a
    | .annual,.extended => b
    | .halfYear,.usual => u
    | .halfYear,.extended => v, rfl, rfl, rfl⟩

-- Outcomes in integer units from zero to cap. Both completions preserve
-- the observed arms while reversing the sign at fixed usual package.
theorem opposite (a b cap : Int) (ha : 0 < a) (hc : a < cap)
    (hb : 0 ≤ b ∧ b ≤ cap) :
    ∃ f g : Response Int, observed f = (a,b) ∧ observed g = (a,b) ∧
      (∀ i p, 0 ≤ f i p ∧ f i p ≤ cap ∧ 0 ≤ g i p ∧ g i p ≤ cap) ∧
      f .halfYear .usual < a ∧ a < g .halfYear .usual := by
  obtain ⟨f, hf, fu, fv⟩ := freeHalfYear a b 0 b
  obtain ⟨g, hg, gu, gv⟩ := freeHalfYear a b cap b
  refine ⟨f,g,hf,hg,?_,by omega,by omega⟩
  simp [observed] at hf hg
  intro i p
  cases i <;> cases p <;> omega

end Schedule
