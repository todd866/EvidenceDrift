namespace BuriedShore

-- Ages in years before present. Larger is earlier.
theorem earliest (old buried mound : Nat)
    (a : 7030 ≤ old) (b : old ≤ 7360)
    (c : 6295 ≤ buried) (d : buried ≤ 6506)
    (e : 5900 ≤ mound) (f : mound ≤ 5970) :
    buried + 524 ≤ old ∧ old ≤ buried + 1065 ∧
    mound + 325 ≤ buried ∧ buried ≤ mound + 606 := by omega

theorem orderOpen :
    (∃ (x y : Nat), 6290 ≤ x ∧ x ≤ 6590 ∧ 6295 ≤ y ∧ y ≤ 6506 ∧ x < y) ∧
    (∃ (x y : Nat), 6290 ≤ x ∧ x ≤ 6590 ∧ 6295 ≤ y ∧ y ≤ 6506 ∧ y < x) := by
  constructor
  · exact ⟨6300, 6400, by decide⟩
  · exact ⟨6500, 6400, by decide⟩

end BuriedShore
