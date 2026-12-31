namespace RepeatedOncology

-- Conditional on two copies of each named randomised population.
-- Other rows are allowed to overlap arbitrarily.
theorem ceiling (printed other unique : Nat)
    (slots : printed = other + 882 + 361 + 882 + 361)
    (union : unique ≤ other + 882 + 361) :
    unique + 1243 ≤ printed ∧ (printed = 5930 → unique ≤ 4687) ∧
    (printed = 8880 → unique ≤ 7637) := by omega

-- Objective response means CR or PR, mutually exclusive. Both sources
-- partition the same trial by assignment, one also subdivides by age.
theorem responseCounts (treated control : Nat)
    (a : treated = 7 + 25) (b : control = 1 + 6) :
    treated = 22 + 10 ∧ control = 5 + 2 ∧ treated + control = 39 ∧
    treated + control ≠ 36 ∧ treated + control ≠ 34 := by omega

-- The two disjoint pembrolizumab arms alone exceed 141.
theorem minimumResponses (mono combo other : Nat)
    (a : mono = 15 + 36) (b : combo = 18 + 84) :
    141 < mono + combo ∧ 141 < mono + combo + other := by omega

end RepeatedOncology
