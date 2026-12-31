import Std
namespace Bay

-- For 17 observations measured in tenths of a per mil, the sum of
-- squared deviations times 17 is at least this large at any centre.
theorem spread (extra : Nat) :
    17 * 301503 - 2207^2 + extra > 17 * 32 * 16^2 := by omega

-- At a common centre c = a / b in tenths, the gap from the
-- minimum is a square. All later observations add nonnegative terms.
theorem centre (a b : Int) :
    17 * (301503*b^2 - 2*2207*a*b + 17*a^2) =
    254702*b^2 + (17*a - 2207*b)^2 := by
  grind

theorem scraperThreshold (count : Nat) :
    27 * 89 < count * 73 ↔ 33 ≤ count := by omega

end Bay
