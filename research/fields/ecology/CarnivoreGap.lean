-- Young and old records flank a window regardless of the exact dates.
-- Presence throughout the intervening range is a separate premise.
theorem throughWindow (present : Nat → Prop)
    (young youngMax lo hi oldMin old : Nat)
    (youngDate : young ≤ youngMax) (oldDate : oldMin ≤ old)
    (left : youngMax < lo) (right : hi < oldMin)
    (continuity : ∀ t, young ≤ t → t ≤ old → present t) :
    ∀ t, lo ≤ t → t ≤ hi → present t := by
  intro t ht hu
  apply continuity <;> omega

-- In years before present, disappearance must be younger than or equal to a record.
theorem recentLoss (loss fossil upper cutoff : Nat)
    (order : loss ≤ fossil) (dating : fossil ≤ upper) (bound : upper ≤ cutoff) :
    loss ≤ cutoff := by omega
