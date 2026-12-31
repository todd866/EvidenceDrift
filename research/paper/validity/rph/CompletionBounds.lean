namespace CompletionBounds

-- A known row has equal scores under either completion. Unknown rows
-- have paired rule differences for the two possible binary outcomes.
inductive Attains : List (Int × Int) → Int → Prop
| nil : Attains [] 0
| left {xs s} (a b : Int) : Attains xs s → Attains ((a,b)::xs) (a+s)
| right {xs s} (a b : Int) : Attains xs s → Attains ((a,b)::xs) (b+s)

def lower : List (Int × Int) → Int
| [] => 0
| (a,b)::xs => min a b + lower xs

def upper : List (Int × Int) → Int
| [] => 0
| (a,b)::xs => max a b + upper xs

theorem bounds {xs s} (h : Attains xs s) : lower xs ≤ s ∧ s ≤ upper xs := by
  induction h <;> simp only [lower,upper] <;> omega

theorem sharp (xs : List (Int × Int)) :
    Attains xs (lower xs) ∧ Attains xs (upper xs) := by
  induction xs with
  | nil => exact ⟨.nil,.nil⟩
  | cons p xs ih =>
    obtain ⟨a,b⟩ := p
    by_cases h : a ≤ b
    · simp only [lower,upper,show min a b = a by omega,show max a b = b by omega]
      exact ⟨.left _ _ ih.1,.right _ _ ih.2⟩
    · have h' : b ≤ a := by omega
      simp only [lower,upper,show min a b = b by omega,show max a b = a by omega]
      exact ⟨.right _ _ ih.1,.left _ _ ih.2⟩

end CompletionBounds
