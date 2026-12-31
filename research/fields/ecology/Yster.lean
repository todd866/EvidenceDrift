import Std
namespace Yster

-- At least 90% are below the base cutoff, and at least 97.5%
-- above the top cutoff. The joint event need not assume independence.
theorem overlap (n both baseOnly topOnly neither : Nat)
    (all : n = both + baseOnly + topOnly + neither)
    (b : 10 * (both + baseOnly) ≥ 9 * n)
    (t : 40 * (both + topOnly) ≥ 39 * n) :
    8 * both ≥ 7 * n := by omega

-- Ages in tenths of a year. For 1.25 metres to accumulate faster
-- than 20 metres over 65,000 years, 16 times the span must be <65000 y.
theorem span (base top : Int) (b : base ≤ 1173422) (t : 1139900 ≤ top) :
    16 * (base - top) < 650000 := by omega

-- The same endpoint constraints cannot guarantee the faster comparator.
theorem alternative : 16 * (1173422 - 1139900 : Int) > 350000 := by decide
end Yster
