import Std
namespace ProfileBrow

-- Scaled by 10,000. Nearest-thousandth rounding. Bound the ratio
-- before evaluating any reference distribution.
theorem eyelid (effect se : Nat) (he : effect ≤ 485) (hs : 85 ≤ se) :
    100 * effect < 571 * se := by omega

-- Means scaled by 1000. All displayed means may vary by half
-- the last printed decimal. Heterozygotes remain above either endpoint.
theorem means (g0 one two : Nat) (a : g0 ≤ 515) (b : 735 ≤ one)
    (c : two ≤ 575) : g0 + 220 ≤ one ∧ two + 160 ≤ one := by omega

-- At least two, at most 85 distinct phenotype tests in this sensitivity.
theorem two_tests (k : Nat) (hk : k ≥ 2) :
    448 * k > 500 := by omega
end ProfileBrow
