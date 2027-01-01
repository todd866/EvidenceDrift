import Std

-- Each count is one hundred-millionth of strain. Allow a full last place
-- either way on the printed values. Use 150, 200, 250 and 350 model units.
def lower7 (p : Nat × Nat) : Bool := 100*(p.2+1) ≤ 93*(p.1-1)
def higher7 (p : Nat × Nat) : Bool := 107*(p.1+1) ≤ 100*(p.2-1)

def switches (a b c d : Nat × Nat) : Bool :=
  lower7 a && higher7 b && lower7 c && higher7 d

example : switches (211051,194817) (323104,348228) (535473,497756) (542812,620292) = true := by decide
example : switches (211052,194855) (322836,348062) (535516,497419) (541952,620597) = true := by decide

theorem lower7_sound (p : Nat × Nat) (a b : Nat)
    (ha : p.1 ≤ a+1) (hb : b ≤ p.2+1) (h : lower7 p) :
    100*b ≤ 93*a := by
  simp [lower7] at h
  omega

theorem higher7_sound (p : Nat × Nat) (a b : Nat)
    (ha : a ≤ p.1+1) (hb : p.2 ≤ b+1) (h : higher7 p) :
    107*a ≤ 100*b := by
  simp [higher7] at h
  omega

-- A cumulative statistic cannot have crossed earlier if still below the cut.
theorem crossing_order (f g : Nat → Nat) (t cut : Nat)
    (mono : ∀ i j, i ≤ j → g i ≤ g j)
    (hf : cut ≤ f t) (hg : g t < cut) :
    (∃ i, i ≤ t ∧ cut ≤ f i) ∧ (∀ j, cut ≤ g j → t < j) := by
  refine ⟨⟨t, Nat.le_refl t, hf⟩, ?_⟩
  intro j hj
  by_cases h : j ≤ t
  · have := mono j t h
    omega
  · omega
