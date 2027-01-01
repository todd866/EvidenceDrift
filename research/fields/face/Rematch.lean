namespace Rematch
-- Count no-attempt bouts in the three time bands, in chronological order.
-- With a common window and a homogeneous Poisson rate, short windows
-- have greater probability of zero events. This lemma only checks the data.
theorem ordered : 50 * 209 > 26 * 110 ∧ 26 * 514 > 19 * 209 := by decide

-- After dropping ties, manual brow, no attempt versus at least one.
theorem gap : 100 * (57 * 723) > 100 * (366 * 92) + 11 * 92 * 723 := by decide

-- Within one time band the expected number of marked KO bouts after
-- uniform reassignment is m*k/n. The other group receives the remainder.
theorem allocation (n m k : Nat) (h : m ≤ n) :
    m*k + (n-m)*k = n*k := by rw [← Nat.add_mul, Nat.add_sub_of_le h]
end Rematch
