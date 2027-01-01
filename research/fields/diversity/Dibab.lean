import Std
-- Given a measured separation over 284 m and at most ten metres
-- of error on each end, the residual exceeds 264 m (centimetre units).
theorem dibab_separation (measured actual errA errB : Nat)
    (bound : measured ≤ actual + errA + errB)
    (a : errA ≤ 1000) (b : errB ≤ 1000) (d : 28400 < measured) :
    26400 < actual := by omega

-- Conditional on the laboratory intervals, the shell ages remain
-- separated by at least 19,995 calendar years.
theorem dibab_age_gap (young old : Nat)
    (hy : young ≤ 19975) (ho : 39970 ≤ old) :
    19995 ≤ old - young := by omega
