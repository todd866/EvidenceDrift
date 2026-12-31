import Std

-- Within one trial let u, p, m be outcome means on a common integer grid
-- under usual care, an added peer service and its staffed alternative.
-- Construct any staffing contrast while holding both observed arms fixed.
theorem staffing_free (u p target : Int) :
    ∃ m : Int, (p - u) = (p - m) + (m - u) ∧ p - m = target := by
  exact ⟨p - target, by omega⟩

-- Even if adding the alternative cannot worsen outcomes and all three
-- means lie on a bounded scale, the sign can still reverse.
theorem sign_free (u p top : Int) (hu : 0 ≤ u) (hp : u < p) (ht : p < top) :
    ∃ a b : Int, 0 ≤ a ∧ u ≤ a ∧ a ≤ top ∧ 0 ≤ b ∧ u ≤ b ∧ b ≤ top ∧
    p - a > 0 ∧ p - b < 0 ∧
    p - u = (p - a) + (a - u) ∧ p - u = (p - b) + (b - u) := by
  exact ⟨u, top, by omega⟩

-- The same ambiguity survives any finite collection of package contrasts.
theorem version_shift (I : Type) (d : I → Int) (target : Int) :
    ∃ rest : I → Int, ∀ i, d i = target + rest i := by
  exact ⟨fun i => d i - target, fun i => by change d i = target + (d i - target); omega⟩
