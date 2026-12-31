namespace MortalityPartition

-- Unique reconstruction from a binary event and exposure partition.
theorem complement (total events exposed both otherEvents otherSurvivors : Nat)
    (he : events = both + otherEvents)
    (hn : total = exposed + otherEvents + otherSurvivors) :
    otherEvents = events - both ∧
    otherSurvivors = total - exposed - (events - both) ∧
    (both + otherSurvivors = events ↔ otherSurvivors = otherEvents) := by
  omega

theorem source (x y : Nat) (deaths : 100 = 5 + x) (alive : 55 = 1 + y) :
    x = 95 ∧ y = 54 ∧ 5 + y = 59 ∧ 5 + y ≠ 100 := by omega

end MortalityPartition
