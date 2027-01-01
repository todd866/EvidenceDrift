namespace SdgOne

theorem counts : 38 * 1117 > 160 * 181 ∧ 57 * 1116 < 179 * 406 := by decide
theorem scraper : 14 = 11 + 2 + 0 + 1 ∧ 418 = 276 + 81 + 60 + 1 := by decide

-- Each mean in tenths of a millimetre. Allow half a tenth of rounding
-- either way by representing twice the original values.
theorem length (br bu fr fu : Int) (a : 1119 ≤ br) (b : bu ≤ 865)
    (c : fr ≤ 813) (d : 777 ≤ fu) : 218 ≤ (br - bu) - (fr - fu) := by omega
end SdgOne
