-- Common denominators, with counts or scaled percentages.
theorem untriedReceipt (received attempted overlap untried : Nat)
    (partition : received = overlap + untried) (subset : overlap ≤ attempted) :
    received ≤ attempted + untried := by omega

-- When both responses favour staying, observing which event occurred
-- cannot improve the gross payoff over always staying.
theorem unchangedAction (stayA stayB leaveA leaveB : Nat)
    (a : leaveA ≤ stayA) (b : leaveB ≤ stayB) :
    max stayA leaveA + max stayB leaveB =
      max (stayA + stayB) (leaveA + leaveB) := by omega

-- With opposite preferences the gain is the smaller weighted regret.
theorem switchGain (stayA stayB leaveA leaveB : Nat)
    (a : leaveA ≤ stayA) (b : stayB ≤ leaveB) :
    max stayA leaveA + max stayB leaveB =
      max (stayA + stayB) (leaveA + leaveB) + min (stayA - leaveA) (leaveB - stayB) := by
  omega
