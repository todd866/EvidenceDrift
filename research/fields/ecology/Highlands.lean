import Std
namespace Highlands
-- Earliest possible time spread across three closed intervals.
theorem spread (a b c d e f w : Int) (ab : a ≤ b) (cd : c ≤ d) (ef : e ≤ f)
    (hw : 0 ≤ w) :
    (∃ start : Int, start ≤ b ∧ start ≤ d ∧ start ≤ f ∧
      a ≤ start+w ∧ c ≤ start+w ∧ e ≤ start+w) ↔
      max a (max c e) - min b (min d f) ≤ w := by
  constructor
  · rintro ⟨s,h⟩
    omega
  · intro h
    exact ⟨min b (min d f), by omega⟩
end Highlands
