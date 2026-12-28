/- Two binary indicators on the same n people in one arm and time window.
The counts are people with a lab event and people with a recorded adverse
event. No nesting or independence is assumed. The margins alone cannot
identify individuals or explain why the indicators differ. -/
namespace EndpointOverlap

def feasible (n lab reported labOnly : Nat) : Prop :=
  ∃ both reportOnly neither : Nat,
    labOnly + both = lab ∧ reportOnly + both = reported ∧
    labOnly + both + reportOnly + neither = n

theorem exactRange (n lab reported labOnly : Nat)
    (hl : lab ≤ n) (hr : reported ≤ n) :
    feasible n lab reported labOnly ↔
      lab - reported ≤ labOnly ∧ labOnly ≤ min lab (n - reported) := by
  constructor
  · rintro ⟨both, reportOnly, neither, margins⟩
    omega
  · intro bounds
    refine ⟨lab - labOnly, reported - (lab - labOnly), n - (reported + labOnly), ?_⟩
    omega

theorem bothExtremes (n lab reported : Nat) (hl : lab ≤ n) (hr : reported ≤ n) :
    feasible n lab reported (lab - reported) ∧
    feasible n lab reported (min lab (n - reported)) := by
  rw [exactRange _ _ _ _ hl hr, exactRange _ _ _ _ hl hr]
  omega

theorem labExample (k : Nat) :
    feasible 208 186 53 k ↔ 133 ≤ k ∧ k ≤ 155 := by
  rw [exactRange _ _ _ _ (by decide) (by decide)]
  omega

end EndpointOverlap
