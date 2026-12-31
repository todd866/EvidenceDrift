import Std

-- Nonreceipt and loss partition into three disjoint cells.
-- Of 25 lost, 68% reported as receiving no sessions (nearest percent).
theorem wrap_union (lostOnly neitherReceivedNorFollowed missedOnly : Nat)
    (lost : lostOnly + neitherReceivedNorFollowed = 25)
    (nonreceipt : missedOnly + neitherReceivedNorFollowed = 43)
    (lo : 135*25 ≤ 200*neitherReceivedNorFollowed)
    (hi : 200*neitherReceivedNorFollowed ≤ 137*25) :
    neitherReceivedNorFollowed = 17 ∧
    lostOnly + neitherReceivedNorFollowed + missedOnly = 51 := by omega

-- At the final assessment, at most 56 assigned participants were absent.
theorem final_absent (absent : Nat) (h : absent + 220 = 276) :
    absent = 56 ∧ absent < 68 := by omega
