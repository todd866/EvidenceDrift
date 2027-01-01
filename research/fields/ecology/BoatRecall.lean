-- If accepting either report adds more false ties than true ties
-- among discordant reports, requiring both makes fewer errors.
theorem stricterRule (sharedErrors falseSingles trueSingles : Nat)
    (h : trueSingles < falseSingles) :
    sharedErrors + trueSingles < sharedErrors + falseSingles := by omega

-- 1,928 reports have no second confirmation.
theorem lamaleraCut (falseSingles trueSingles : Nat)
    (h : falseSingles + trueSingles = 1928) :
    (trueSingles < falseSingles ↔ 964 < falseSingles) := by omega
