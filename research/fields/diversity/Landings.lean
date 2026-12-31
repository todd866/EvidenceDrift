import Std
namespace Landings

-- Probability inequalities expressed as counts with a common denominator.
-- Retaining at least 90% can increase a rare fraction by at most 10/9.
theorem filter_bound (n retained event joint : Nat)
    (keep : 9 * n ≤ 10 * retained)
    (rare : 10000 * event ≤ 128 * n)
    (subset : joint ≤ event) :
    9000 * joint ≤ 128 * retained := by omega

-- At least one episode with more than 155 female arrivals survives
-- as a property of over 99.7% of the retained schedules under the bounds.
theorem large_episode (n retained allSmall : Nat)
    (keep : 9 * n ≤ 10 * retained)
    (rare : 10000 * allSmall ≤ 26 * n) :
    997 * retained ≤ 1000 * (retained - allSmall) := by omega

theorem regular (i : Nat) (h : 10 ≤ i) :
    i + 8 * (i+1) = 9*i + 8 ∧ i + 8 * (i+1) ≤ 10*i ∧
    10*i < i + 9 * (i+1) := by omega
end Landings
