namespace Cutoff

-- Of n patients with y events, remove k patients with e events.
def feasible (n y k e : Nat) : Prop :=
  e ≤ k ∧ e ≤ y ∧ k + y ≤ n + e ∧ k < n

theorem sharp {n y k : Nat} (h : k < n) (g : y ≤ n) :
    feasible n y k (min k y) ∧ feasible n y k (k+y-n) ∧
    ∀ e, feasible n y k e → y - min k y ≤ y-e ∧ y-e ≤ y-(k+y-n) := by
  unfold feasible
  refine ⟨by omega, by omega, ?_⟩
  intro e he
  omega

-- Equal numbers removed per arm. Extreme event allocations minimise the difference.
def lowerPositive (n y m z k : Nat) : Bool :=
  decide (z*(n-k) < (y-k)*(m-k))

theorem integerSteps (p : Nat → Bool) (k : Nat)
    (h : (List.range k).all p = true) : ∀ i < k, p i = true := by
  intro i hi
  exact List.all_eq_true.mp h i (List.mem_range.mpr hi)

theorem itt : ∀ i < 9, lowerPositive 151 62 154 55 i = true :=
  integerSteps _ _ (by decide)
theorem transfer : ∀ i < 18, lowerPositive 122 62 145 54 i = true :=
  integerSteps _ _ (by decide)

theorem flips :
    feasible 151 62 9 9 ∧ feasible 154 55 9 0 ∧ 53*145 < 55*142 ∧
    feasible 122 62 18 18 ∧ feasible 145 54 18 0 ∧ 44*127 < 54*104 := by
  unfold feasible
  omega
end Cutoff
