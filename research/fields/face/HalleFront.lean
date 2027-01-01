namespace HalleFront

-- Relative strain changes in 100,000ths of a percentage point.
-- Lower is preferable. A plan may beat the alternative while both
-- raise strain over the original zero reference.
theorem both_rise (centre mix : Int)
    (win : mix < centre) (rise : 0 < mix) : 0 < centre := by omega

-- On a grid where mix wins every time, any improvement of centre
-- is also an improvement of mix. Exclude ties with baseline.
theorem partition (both mixOnly neither : Nat)
    (n : both + mixOnly + neither = 24)
    (m : both + mixOnly = 10) (c : both = 4) :
    mixOnly = 6 ∧ neither = 14 := by omega

end HalleFront
