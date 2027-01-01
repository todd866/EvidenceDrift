-- Young locals a, young Jeju b. Known young y, missing ages u.
theorem youngBounds (a b l j y u : Nat) (hl : a ≤ l) (hj : b ≤ j)
    (hy : y ≤ a+b) (hu : a+b ≤ y+u) :
    y-j ≤ a ∧ a ≤ min l (y+u) ∧ y-l ≤ b ∧ b ≤ min j (y+u) := by
  omega
