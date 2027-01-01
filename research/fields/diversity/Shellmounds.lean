import Std
namespace Shellmounds

-- If all reported differences estimate a single additive scale, at least
-- one edge must move by a third of the discrepancy. Units are millionths.
theorem triangle (e m l a b c r : Int)
    (em : m - e ≤ a + r) (ml : l - m ≤ b + r) (el : c - r ≤ l - e) :
    c - a - b ≤ 3 * r := by omega

theorem modern (e m l r : Int)
    (em : m - e ≤ 2145 + r) (ml : l - m ≤ 650 + r) (el : 3802 - r ≤ l - e) :
    336 ≤ r := by omega

theorem historical (e m l r : Int)
    (em : m - e ≤ 1936 + r) (ml : l - m ≤ 1433 + r) (el : 3965 - r ≤ l - e) :
    199 ≤ r := by omega
end Shellmounds
