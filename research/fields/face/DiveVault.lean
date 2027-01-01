-- Threshold comparisons in units of one millionth, using lower
-- bounds for the observed minima. No independence assumption.
theorem markerScreens :
    50000 < 7 * 18400 ∧ 50000 < 105 * 17900 := by decide

-- Standard errors in millionths of transformed phenotype units.
theorem precisionContrast :
    19 * 3396 < 64990 ∧ 64990 < 20 * 3396 := by decide
