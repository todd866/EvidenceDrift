import Std
namespace Qafzeh

-- Heights in hundredths of a millimetre. The two measured stratified
-- comparators cannot match a measured Qafzeh height to within 8 mm.
theorem gap (q m : Nat) (hq : 2406 ≤ q) (hm : m ≤ 1584) :
    m + 822 ≤ q := by omega

-- At least 10 taller pairs are known among 7 x 3 possible pairs.
-- A strict majority requires at least one further taller pair.
theorem majority (known unknown : Nat) (h : known = 10) :
    2 * (known + unknown) > 21 ↔ 1 ≤ unknown := by omega

-- The two fixed-margin tails for three stratified comparators are
-- 1/120 and 8/120. Including a fourth gives 1/330 and 8/330.
theorem sensitivity :
    20 * 1 < 120 ∧ 120 < 20 * 8 ∧ 20 * 8 < 330 := by decide
end Qafzeh
