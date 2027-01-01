import Std
namespace IslandCut
-- Integer centimetres. The low stand must cover the last dry route
-- and the high stand must still be below the basin sill.
theorem interval (route sill rangeCm : Int) :
    (∃ low : Int, route ≤ low ∧ low + rangeCm < sill) ↔
      rangeCm < sill - route := by
  constructor
  · rintro ⟨low,h,k⟩
    omega
  · intro h
    exact ⟨route, by omega, by omega⟩

theorem sensitivity (route : Int) (a : -1227 ≤ route) (b : route ≤ -1226) :
    (∃ low : Int, route ≤ low ∧ low + 200 < -900) ∧
    ¬ (∃ low : Int, route ≤ low ∧ low + 370 < -900) := by
  rw [interval,interval]
  omega
end IslandCut
