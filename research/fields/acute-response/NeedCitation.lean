import Std

-- Table 4. Count initial dissenters within involuntary admissions,
-- then involuntary admissions within dissenters.
example : 36 < 40 ∧ 36 > 26 := by decide

-- Of 64 initial dissenters in Table 2, 26 are known voluntary.
-- At least 40 initial endorsers are known involuntary.
theorem recovered_bound (dis agree : Nat) (d : dis + 26 ≤ 64)
    (a : 40 ≤ agree) : dis < agree := by omega

-- Of 33 new endorsements, no joint utility count was reported.
theorem joint_unconstrained (n : Nat) (h : n ≤ 33) :
    ∃ other : Nat, n + other = 33 := by
  exact ⟨33-n, by omega⟩

-- Observed yes/no transitions put exact bounds on ordinal direction.
theorem movement (upStable downStable : Nat)
    (limit : upStable + downStable ≤ 219) :
    33 ≤ 33 + upStable ∧ 33 + upStable ≤ 252 ∧
    9 ≤ 9 + downStable ∧ 9 + downStable ≤ 228 := by omega
