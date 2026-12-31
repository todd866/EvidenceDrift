namespace UgandaCapacity

-- Client-equivalent capacity at fixed facilitator hours and group size.
-- Minutes of non-session work are charged per group in both models.
theorem threshold (prep : Nat) :
    185000 * (540 + prep) ≤ 150000 * (720 + prep) ↔ prep ≤ 231 := by
  omega

theorem ceiling (extra : Nat)
    (budget : (150000 + extra) * (540 + 1080) ≤ 150000 * (720 + 1080)) :
    extra ≤ 16666 := by
  omega

-- If the old service required 18 hours of preparation, how much
-- can the new one use while adding at least 35,000 places?
theorem changedWork (newPrep : Nat) :
    185000 * (540 + newPrep) ≤ 150000 * (720 + 1080) ↔ newPrep ≤ 919 := by
  omega
end UgandaCapacity
