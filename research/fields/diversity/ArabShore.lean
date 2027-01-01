import Std
-- Centimetres. Under common monotone uplift, moving from 19.73 to
-- 40.64 ka cannot decrease cumulative uplift. Allow a separate correction
-- of at most e at each date.
theorem dibab_min_error (young old e : Int)
    (order : young ≤ old) (y : 12173 - e ≤ young) (o : old ≤ 8393 + e) :
    1890 ≤ e := by omega

-- A shore represented in present relief at nonnegative height cannot
-- have modelled ancient dry land below present zero.
theorem raised_shore (sea rise land : Int)
    (h : 0 ≤ sea + rise) (dry : sea + rise < land) : 0 < land := by omega
