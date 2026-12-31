namespace PoolUnits

-- Each column family is ordered by recipient type and single/double transfer.
theorem outcomeMismatch :
    66+93+37+34 = 230 ∧ 13+22+10+20 = 65 ∧
    58+87+34+31 = 210 ∧ 12+20+9+18 = 59 ∧
    95+100+58+41 = 294 ∧ 19+26+25+33 = 103 ∧
    230*59 < 210*65 := by decide

-- One transfer can account for two embryos. A count of successful embryos
-- alone cannot distinguish paired from separate successes.
theorem separate {single double x y : Nat}
    (hs : x ≤ single) (hd : y ≤ double) :
    x + 2*y ≤ single + 2*double ∧ x+y ≤ single+double := by omega

-- If e successes occur on n transfers, at most d double successes can
-- share a transfer when there are d double transfers.
theorem bounds {e n d s pairs : Nat} (h : e = s+pairs)
    (hp : pairs ≤ d) (hs : s ≤ n) (ht : pairs ≤ s) :
    e-d ≤ s ∧ e ≤ 2*s ∧ s ≤ min n e := by omega

end PoolUnits
