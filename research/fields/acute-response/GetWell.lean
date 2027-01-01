import Std
namespace GetWell

/-- If the small group is nested, scatter around the full mean splits into
the subset's within scatter, a nonnegative shift and remaining scatter.
Inputs use squared hundredths. This lemma assumes the decomposition. -/
theorem incompatible (within shift remainder total : Nat)
    (partition : total = within + shift + remainder)
    (small : 21 * 895^2 ≤ within) (large : total ≤ 31 * 615^2) : False := by
  omega

/-- Even allowing the larger group's divisor to be n cannot bridge the gap. -/
theorem robust (within total : Nat)
    (nested : within ≤ total) (small : 21 * 895^2 ≤ within)
    (large : total ≤ 32 * 615^2) : False := by
  omega

/-- With a 32-person full sample and ordinary sample SDs, at most
15 participants could form a subgroup with the reported dispersion. -/
theorem sizeLimit (k : Nat) (bound : (k - 1) * 895^2 ≤ 31 * 615^2) :
    k ≤ 15 := by
  omega
end GetWell
