namespace Bridge

-- Four cells count specifications by whether changing the Ho numerator
-- moves the lower confidence limit above one with and without COMPETE.
-- Given only the two marginal totals, bound the with-only count.
theorem dependence (both withOnly withoutOnly neither : Nat)
    (n : both + withOnly + withoutOnly + neither = 256)
    (h : both + withOnly = 254) (k : both + withoutOnly = 65) :
    189 ≤ withOnly ∧ withOnly ≤ 191 := by omega

-- A tabulation in which both misses with COMPETE are also misses without
-- COMPETE would be incompatible with a nonempty without-only cell.
theorem exact (both withOnly withoutOnly neither : Nat)
    (n : both + withOnly + withoutOnly + neither = 256)
    (h : both + withOnly = 254) (k : both + withoutOnly = 65)
    (m : neither = 2) :
    both = 65 ∧ withOnly = 189 ∧ withoutOnly = 0 := by omega

end Bridge
