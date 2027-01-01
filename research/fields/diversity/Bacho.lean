namespace Bacho

-- For unstandardised scores on a common scale, a switch of order is
-- compatible with an unchanged first affinity. Construct such scores
-- for any two positive margins. Z scores are not added or subtracted.
theorem fixedFirst (earlyMargin lateMargin : Int)
    (early : 0 < earlyMargin) (late : 0 < lateMargin) :
    ∃ t kEarly kLate : Int, 0 ≤ kEarly ∧ kEarly < t ∧ t < kLate ∧
      t - kEarly = earlyMargin ∧ kLate - t = lateMargin := by
  exact ⟨earlyMargin, 0, earlyMargin + lateMargin, by omega⟩

-- A switch forces at least one of the two affinities to change.
theorem change (t k t' k' : Int) (a : k < t) (b : t' < k') :
    t' < t ∨ k < k' := by omega

end Bacho
