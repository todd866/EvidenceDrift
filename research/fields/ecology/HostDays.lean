namespace HostDays
-- Scenario: 82 equal-weight cases, a cost per waiting day in millionths
-- of the value of one paired wind sign, fixed waits 27 and 87.
theorem breakEven (cost : Nat) :
    74*1000000 + 82*27*cost > 13*1000000 + 82*87*cost ↔
    cost ≤ 12398 := by omega
-- Out of 91 starting dates 82 qualify on the first leg. Aggregate over
-- 13 years of seven dates. Even concentrating successes, 74 require 11 years.
theorem years (represented : Nat) (capacity : 74 ≤ 7 * represented) :
    11 ≤ represented := by omega
end HostDays
