import Std

namespace CapClock

/-- An affine contrast on a rational grid, for example a log odds difference. -/
def atTime (baseline slope time : Rat) : Rat := baseline + slope * time

/-- The same slope allows every endpoint if the baseline contrast is free. -/
theorem endpointRange (slope time target : Rat) :
    ∃ baseline, atTime baseline slope time = target := by
  refine ⟨target - slope * time, ?_⟩
  unfold atTime
  grind

theorem noSlopeDecoder (time : Rat) :
    ¬ ∃ estimate : Rat → Rat, ∀ baseline slope, estimate slope = atTime baseline slope time := by
  rintro ⟨estimate, h⟩
  obtain ⟨b, hb⟩ := endpointRange (-1) time (estimate (-1) + 1)
  have he := h b (-1)
  grind

/-- Changing the time unit preserves predictions when both factors are converted. -/
theorem rescale (baseline slope time factor : Rat) (hf : factor ≠ 0) :
    atTime baseline (slope * factor) (time / factor) = atTime baseline slope time := by
  unfold atTime
  grind

end CapClock
