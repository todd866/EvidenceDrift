import Std

-- Each cell counts sites by reference and sampled allele (derived or ancestral).
def passes (both refOnly sampleOnly : Nat) : Prop :=
  15 ≤ both + refOnly ∧ 3 * (both + sampleOnly) ≤ 10 * both

-- All numerators permitted by the fraction cutoff can coexist with the
-- reference cutoff, even for small positive denominators.
theorem feasible (m n : Nat) (le : m ≤ n) (rate : 3 * n ≤ 10 * m) :
    ∃ r s, passes m r s ∧ m + s = n := by
  refine ⟨15 - m, n - m, ?_⟩
  unfold passes
  omega

example : passes 3 12 3 ∧ 3 + 3 < 15 := by
  unfold passes
  decide
