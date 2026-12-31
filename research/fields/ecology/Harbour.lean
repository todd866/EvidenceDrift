import Std
namespace Harbour

-- Table 4 pooled column alone. Both groups have outside rate at least 0.2685.
theorem outside (a b n m : Nat) (size : n + m = 4807)
    (low : 537 * n ≤ 2000 * a) (high : 537 * m ≤ 2000 * b) :
    1291 ≤ a + b := by omega

-- Allow an error budget for mismatched snapshots. The 1317 input is from Python.
theorem additions (left added gap : Nat) (bound : 1317 ≤ left)
    (account : left ≤ 882 + added + gap) : 435 ≤ added + gap := by omega

-- Setting the fraction of returns requires more than the flow totals.
theorem arrivals (k : Nat) (hk : k ≤ 408) :
    ∃ newcomers : Nat, k + newcomers = 408 ∧ 4396 + k + newcomers + 36 = 4421 + 419 := by
  exact ⟨408 - k, by omega⟩
end Harbour
