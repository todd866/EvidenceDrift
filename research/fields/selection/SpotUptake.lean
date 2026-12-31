namespace SpotUptake

-- Same observed assignment totals, different binary engagement criteria.
theorem ranking : 2416 * 6230 > 1927 * 6227 ∧
    767 * 6230 < 1612 * 6227 ∧ 117 * 6230 < 1049 * 6227 := by decide

-- Scale expected event masses to 6227 * 6187. Under a common stratum
-- mix, x is the unobserved control mass in would-engagers, y the rest.
-- k is the skills arm's recorded count among ever-engagers.
def feasible (x y : Nat) : Prop :=
  x + y = 162 * 6227 ∧ x ≤ 2416 * 6187 ∧ y ≤ 3811 * 6187

-- If the offered count is interior to the control range, both signs fit
-- even fixing the offered counts in both strata. No survival claim.
theorem opposite (k : Nat) (lo : 1 ≤ k) (hi : k ≤ 163) :
    ∃ x y u v : Nat, feasible x y ∧ feasible u v ∧
      x < k * 6187 ∧ k * 6187 < u := by
  refine ⟨0,162*6227,162*6227,0,?_,?_,?_,?_⟩
  all_goals first | omega | (unfold feasible; omega)

theorem boundary (k x y : Nat) (h : feasible x y) (hk : 164 ≤ k) :
    x < k * 6187 := by
  unfold feasible at h
  omega
end SpotUptake
