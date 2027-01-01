import Std
-- Table 13.2. Both component rates in units of 1/100000.
def fittedRates : List (Nat × Nat) :=
  [(11592590,15169090), (11651740,745833000), (10831290,1059058000),
   (10696470,161555200), (9615613,67375350), (9917874,153379400)]

theorem above_earlier_limit :
    (fittedRates.filter (fun r => max r.1 r.2 > 90000000)).length = 4 := by
  decide

-- Given the fitted responsibilities, each component's expected total
-- excess length equals the sum assigned to it in the update.
theorem split_excess (n₁ n₂ a b s₁ s₂ : Nat)
    (h₁ : n₁ = a * s₁) (h₂ : n₂ = b * s₂) :
    n₁ * b + n₂ * a = (a*b) * (s₁+s₂) := by
  rw [h₁, h₂, Nat.mul_add]
  ac_rfl
