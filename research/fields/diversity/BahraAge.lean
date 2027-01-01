namespace BahraAge

-- A common deterministic calibration of 6830 +/- 40 BP gives one
-- younger endpoint. Covering both printed endpoints costs >= 169 years.
theorem sharedEndpoint (year tolerance : Int)
    (a : year ≤ 4976 + tolerance)
    (b : 5314 - tolerance ≤ year) : 169 ≤ tolerance := by omega

theorem olderEndpoint (year tolerance : Int)
    (a : year ≤ 5335 + tolerance)
    (b : 5474 - tolerance ≤ year) : 70 ≤ tolerance := by omega

end BahraAge
