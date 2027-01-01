-- Offers in cents, doubled on receipt. The sum does not depend on
-- matching chosen to rejected offers within a session.
theorem coinDifference (chosen rejected : Int) :
    2 * chosen - (chosen + rejected) = chosen - rejected := by omega

theorem netChange (poolChange selectionChange costChange : Int) :
    (poolChange + selectionChange - costChange > 0) ↔
      costChange < poolChange + selectionChange := by omega

-- At most one high rejected donor can be matched to each high selected donor.
theorem forcedLower (highRejected highChosen covered lower : Nat)
    (injective : covered ≤ highChosen)
    (accounted : highRejected ≤ covered + lower) :
    highRejected - highChosen ≤ lower := by omega
