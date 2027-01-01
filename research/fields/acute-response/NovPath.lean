import Std

namespace NovPath

-- Counts in the seven nonempty subsets of three visits.
theorem visits (a b c ab ac bc abc : Nat)
    (w8 : a + ab + ac + abc = 206)
    (w16 : b + ab + bc + abc = 443)
    (w24 : c + ac + bc + abc = 583)
    (ever : a + b + c + ab + ac + bc + abc = 668) :
    358 ≤ bc + abc ∧ bc + abc ≤ 443 ∧ abc ≤ 206 ∧
    a + b + c = 104 + abc ∧ a + b + ab = 85 := by
  omega

-- With 1,297 as denominator and rounding to a tenth of one percent,
-- week 24's printed positive rate alone admits two counts.
theorem finalCount (yes no missing : Nat)
    (total : yes + no + missing = 1297)
    (py : 897 * 1297 ≤ 2000 * yes ∧ 2000 * yes ≤ 899 * 1297)
    (pn : 567 * 1297 ≤ 2000 * no ∧ 2000 * no ≤ 569 * 1297)
    (pm : 533 * 1297 ≤ 2000 * missing ∧ 2000 * missing ≤ 535 * 1297) :
    yes = 583 := by omega

end NovPath
