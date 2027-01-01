namespace NileTime

-- Count each target once. All targets admitting either local proxy
-- fall into three disjoint sets: Egypt only, Morocco only, and both.
theorem overlap (e m both : Nat)
    (all : e + m + both = 78)
    (egypt : e + both = 68) (morocco : m + both = 41) :
    e = 37 ∧ m = 10 ∧ both = 31 := by omega

-- At the reported precision, decomposing a 44.5% local proxy
-- gives 34.532% and 9.968%, preserving the other source's share.
theorem substitution :
    445 * 776 = 345320 ∧ 445 * 224 = 99680 ∧
    345320 + 99680 + 555000 = 1000000 := by decide

end NileTime
