namespace HubContrast

-- A common prediction function cannot distinguish identical input distances.
theorem unchanged {α : Type} (predict : Nat → α) (upland gulf fee : Nat)
    (h : upland ≤ gulf + fee) :
    predict (min upland (gulf + fee)) = predict upland := by
  rw [Nat.min_eq_left h]

-- Distances in hundredths of a kilometre. Bounds are external inputs.
theorem access (upland gulf : Nat) (h : upland ≤ gulf + 3618) :
    min upland (gulf + 4000) = upland := by
  apply Nat.min_eq_left
  omega

end HubContrast
