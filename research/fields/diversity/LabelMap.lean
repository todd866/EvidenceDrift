import Std

-- Three sites can use the same sub-bin or three distinct sub-bins
-- without changing the observed bin. The distinct coordinates reveal site.
theorem collapse (q s : Nat) (hs : s < 3) :
    (3*q+s)/3 = q ∧ (3*q+s)%3 = s ∧ (3*q)/3 = q := by omega

-- Even the least extreme compatible Pelotas fraction exceeds
-- the Bambui fraction by over 55 percentage points.
theorem contrast (n : Nat) (h : n ≤ 580) :
    100 * 493 * 121 > (100 * 36 + 55 * 121) * n := by omega
