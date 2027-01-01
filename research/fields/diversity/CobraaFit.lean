import Std
namespace CobraaFit
-- Differences in thousandths of a percentage point. A pair with
-- opposite gaps over half a point stays reversed even if each of four
-- marker readings is perturbed by as much as a quarter of a point.
theorem stableReverse (a b c d ea eb ec ed : Int)
    (x : a - b > 500) (y : d - c > 500)
    (u : ea ≥ -250) (v : eb ≤ 250)
    (w : ec ≤ 250) (z : ed ≥ -250) :
    a + ea > b + eb ∧ d + ed > c + ec := by omega

-- Tenths of a log likelihood unit, four additional parameters.
theorem penalty (gain : Int) (h : gain ≥ 4497) :
    0 < 2*gain - 80 := by omega
end CobraaFit
