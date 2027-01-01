import Std
namespace TideWalk

/-- On one interval, the earliest dry departure can reproduce every
feasible traversal by waiting. Times are integer ticks. -/
theorem traverse (arrival width duration : Int) :
    (∃ start : Int, arrival ≤ start ∧ -width ≤ start ∧ start + duration ≤ width) ↔
      max arrival (-width) + duration ≤ width := by
  constructor
  · rintro ⟨start,h,j,k⟩
    omega
  · intro h
    exact ⟨max arrival (-width),by omega,by omega,h⟩

/-- For a permanently exposed cell with arrival time x in the forward
cycle and y under time reversal, ask for a stop centred on high water.
T is the length of one full cycle, times measured from its start. -/
theorem stop (x y T margin : Int) :
    (x ≤ T-margin ∧ T+margin ≤ 2*T-y) ↔
      margin ≤ min (T-x) (T-y) := by omega
end TideWalk
