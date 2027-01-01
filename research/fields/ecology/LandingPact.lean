-- Balanced holdings, attack loss six and no credit.
-- m and d in whole percent. At intermediate defence the annualised
-- gain at a mismatch is three, compared with one at either extreme.
theorem intermediate (d m : Nat) (h : 200*(100-d) ≤ d*m) :
    200*(100-d) ≤ 3*(d*m) := by omega

-- At mismatch probability 2/5, the condition is 8*d >= 5.
-- Substituting d = 9/10 * (1 - movement/100).
theorem continuity (movement : Nat) (h : movement ≤ 100) :
    5*1000 ≤ 8*9*(100-movement) ↔ movement ≤ 30 := by omega

-- Scaled frequencies with unit denominator n, equal census,
-- recovery from the shore at one twentieth the inland rate.
theorem reversal (a b n : Nat)
    (low : a+b < n) (inland : 21*n < 2*(a+20*b)) :
    2*a < n ∧ n < 2*b := by omega
