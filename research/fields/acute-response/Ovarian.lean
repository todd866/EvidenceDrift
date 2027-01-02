import Std

namespace Ovarian

-- Counts in any common integer unit. Each hypothesis is a one-sided
-- rounding bound multiplied through by its positive denominator.
theorem rp5 (tp fn fp tn : Nat) (pop : 0 < tp + fn + fp + tn)
    (se : 2000 * tp ≤ 1947 * (tp + fn))
    (sp : 2000 * tn ≤ 1893 * (tn + fp))
    (ppv : 1863 * (tp + fp) ≤ 2000 * tp)
    (npv : 1975 * (tn + fn) ≤ 2000 * tn) : False := by
  omega

theorem mir361 (tp fn fp tn : Nat) (pop : 0 < tp + fn + fp + tn)
    (se : 2000 * tp ≤ 1671 * (tp + fn))
    (sp : 2000 * tn ≤ 1403 * (tn + fp))
    (ppv : 1345 * (tp + fp) ≤ 2000 * tp)
    (npv : 1707 * (tn + fn) ≤ 2000 * tn) : False := by
  omega

theorem peli3 (tp fn fp tn : Nat) (pop : 0 < tp + fn + fp + tn)
    (se : 1771 * (tp + fn) ≤ 2000 * tp)
    (sp : 1585 * (tn + fp) ≤ 2000 * tn)
    (ppv : 2000 * tp ≤ 1511 * (tp + fp))
    (npv : 2000 * tn ≤ 1805 * (tn + fn)) : False := by
  omega

theorem panel (tp fn fp tn : Nat) (pop : 0 < tp + fn + fp + tn)
    (sp : 200 * tn ≤ 155 * (tn + fp))
    (ppv : 200 * tp ≤ 151 * (tp + fp))
    (acc : 175 * (tp + fn + fp + tn) ≤ 200 * (tp + tn)) : False := by
  omega

end Ovarian

#print axioms Ovarian.rp5
#print axioms Ovarian.mir361
#print axioms Ovarian.peli3
#print axioms Ovarian.panel
