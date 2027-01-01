namespace SharedCredit

-- At most two active agreements and at most nineteen visits overall.
theorem worstLoss (a b : Nat) (cap : a+b ≤ 19) : min a b ≤ 9 := by
  omega

-- Compare the two specified plans under a single worst-case failure
-- with probability p/q. Both scores are scaled by q.
theorem splitPreferred (p q : Nat) (prob : p ≤ q) :
    19*(q-p) < 18*(q-p) + 9*p ↔ q < 10*p := by
  omega

end SharedCredit
