import Std
namespace GiRows
-- At one deterministic threshold, each false negative ranks below every
-- false positive. Each true positive ranks above every true negative.
-- Twice the rank score among all remaining pairs lies in [0, 2*rest].
theorem envelope (tp fp tn fnv rest pairs other : Nat)
    (partition : pairs = tp*tn + fnv*fp + rest)
    (bound : other ≤ 2*rest) :
    2*(tp*tn) ≤ 2*(tp*tn)+other ∧
    2*(tp*tn)+other+2*(fnv*fp) ≤ 2*pairs := by omega

-- Yang row as plotted: 40 TP, 25 FP, 10 TN, 75 FN.
-- 115 cases x 35 controls. AUC rounded to 0.823 requires >= 0.8225.
theorem yang (score : Nat)
    (roc : score + 2*(75*25) ≤ 2*(115*35))
    (area : 8225*(2*(115*35)) ≤ 10000*score) : False := by omega

-- Xie row as plotted: 202 TP, 69 FP, 19 TN, 152 FN.
theorem xie (score : Nat)
    (roc : score + 2*(152*69) ≤ 2*(354*88))
    (area : 8535*(2*(354*88)) ≤ 10000*score) : False := by omega
end GiRows
