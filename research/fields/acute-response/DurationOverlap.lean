import Std

namespace DurationOverlap
-- Hypothetical common cohorts, exact tenths of a percentage point.
-- Cross-period overlap cannot exceed the smaller marginal.
def difference (treatedOverlap controlOverlap : Int) :=
  (101 + 303 - treatedOverlap) - (250 + 262 - controlOverlap)

theorem sharp_range (d : Int) :
    (∃ t c : Int, 0 ≤ t ∧ t ≤ 101 ∧ 0 ≤ c ∧ c ≤ 250 ∧ difference t c = d)
    ↔ -209 ≤ d ∧ d ≤ 142 := by
  unfold difference
  constructor
  · rintro ⟨t,c,ht,ht',hc,hc',h⟩
    omega
  · intro h
    by_cases low : d ≤ -108
    · exact ⟨-108-d, 0, by omega⟩
    · exact ⟨0, d+108, by omega⟩

end DurationOverlap
