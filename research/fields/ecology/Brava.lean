import Std
namespace Brava

-- Shell masses, stone masses and bulk weights in centigrams.
-- Comparing ratios by cross multiplication avoids rounded rates.
theorem reversal :
    3575 * 21979 > 5 * (343 * 40437) ∧
    3575 * 24 < 343 * 285 := by decide

-- A common denominator cannot give the reported nested fractions,
-- even allowing rounding to the nearest hundredth in kg per cubic metre.
-- Inputs in thousandths.
theorem nested (all coarse : Nat)
    (hi : all ≤ 22635) (lo : 43565 ≤ coarse) : ¬ coarse ≤ all := by omega

-- 151 specimens rounded to 115 per cubic metre. Volumes in litres.
theorem volume (v : Nat) (low : 229 * v ≤ 302000)
    (high : 302000 ≤ 231 * v) : 1308 ≤ v ∧ v ≤ 1318 := by omega
end Brava
