namespace RoutePractice
-- n trials, s successes, i in-range observations, j improvements.
-- Upper rounding endpoints for 0.178 and 0.022, lower for 0.393.
theorem uncovered (n s i j : Nat)
    (success : 785*n ≤ 2000*s)
    (near : 2000*i ≤ 357*(51*n))
    (improve : 2000*j ≤ 45*i) :
    478*s ≤ 1000*(s-j) := by omega
end RoutePractice
