import Std
namespace Estates
-- A match tolerating d years beyond either interval requires a common
-- shift between the expanded lower and upper constraints.
theorem necessary (lo hi s d : Int) (left : lo - d ≤ s)
    (right : s ≤ hi + d) : lo - hi ≤ 2*d := by omega

theorem sufficient (lo hi d : Int) (bound : lo - hi ≤ 2*d) :
    ∃ s : Int, lo - d ≤ s ∧ s ≤ hi + d := by
  exact ⟨lo - d, by omega⟩

theorem date_bounds (d : Int) :
    (390 ≤ 2*d ↔ 195 ≤ d) ∧ (0 ≤ 2*d ↔ 0 ≤ d) := by omega

-- Tenths of a per mil. A uniform relative offset of 16 erases the
-- smallest strict gap, but a three-pair mean still has positive sign.
theorem offset (total shift : Int) (lower : 71 ≤ total)
    (small : shift ≤ 23) : 0 < total - 3*shift := by omega
end Estates
