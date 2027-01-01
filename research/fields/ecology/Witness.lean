-- Figure 4 first three observers. Excluded choices are those without
-- a recorded look toward both donors in the same session.
theorem first_three (early late excludedEarly excludedLate : Nat)
    (e : early + excludedEarly = 9) (l : late + excludedLate = 3)
    (cap : excludedEarly ≤ 5) :
    4 ≤ early ∧ late ≤ 3 ∧ 8*early ≥ 7*late + 11 := by omega

-- Third observer, sessions 1 to 4. Only two have any recorded look.
theorem missing_look (seen unseen : Nat)
    (total : seen + unseen = 3) (cap : seen ≤ 2) : 1 ≤ unseen := by omega
