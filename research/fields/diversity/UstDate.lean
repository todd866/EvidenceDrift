namespace UstDate

-- Ages in tenths of a year, with any common radiocarbon adjustment
-- absorbed into the same sample age. 29 years per generation.
theorem separation (age : Nat) :
    age + 2060 * 29 = age + 218 * 29 + 53418 := by omega

-- For a fixed number of segments, the best two-rate likelihood is
-- at least the fixed candidate. Here all log scores are scaled integers.
theorem candidate (best candidate single limit : Int)
    (h : candidate ≤ best) (fit : 2 * (best - single) ≤ limit) :
    2 * (candidate - single) ≤ limit := by omega

theorem travel (duration distance : Nat) (d : 4068 ≤ distance)
    (pace : 25 * distance ≤ 50 * duration) : 2034 ≤ duration := by omega
end UstDate
