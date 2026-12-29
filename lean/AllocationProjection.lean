namespace AllocationProjection

-- Each slot in an arm is an assignment. A repeated assignment is one
-- beyond the first for the same subject. This model says nothing about
-- how many wounds were measured, or whether any subjects were shared.
structure Allocation where
  available : Nat
  arms : List Nat
  distinctUsed : Nat
  repeats : Nat

def Consistent (a : Allocation) : Prop :=
  a.distinctUsed ≤ a.available ∧ a.arms.sum = a.distinctUsed + a.repeats

theorem excess (a : Allocation) (h : Consistent a) :
    a.arms.sum - a.available ≤ a.repeats := by
  unfold Consistent at h
  omega

def second (n r : Nat) : Allocation := ⟨20, [5,5,5,5,5], n, r⟩

theorem minimumRepeated (n r : Nat) (h : Consistent (second n r)) : 5 ≤ r := by
  have b := excess _ h
  change 25 - 20 ≤ r at b
  exact b

theorem noPartition (n : Nat) : ¬ Consistent (second n 0) := by
  intro h
  have := minimumRepeated n 0 h
  omega

-- A summary preserving every arm size can still lose the contradiction.
-- A Boolean test on the arm list must give the same answer for both.
theorem noArmOnlyClassifier :
    ¬ ∃ f : List Nat → Bool, ∀ a : Allocation,
      f a.arms = true ↔ Consistent a := by
  rintro ⟨f, hf⟩
  have good := (hf ⟨25, [5,5,5,5,5], 25, 0⟩).mpr (by unfold Consistent; exact ⟨Nat.le_refl _, rfl⟩)
  exact noPartition 20 ((hf (second 20 0)).mp good)

end AllocationProjection
