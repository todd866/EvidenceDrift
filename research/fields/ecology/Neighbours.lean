import Std
namespace Neighbours

-- At a given base, an anchor works if each date has at least one
-- reachable target close enough. The anchor need not be that target.
def works {Time Site : Type} (reach : Time → Site → Prop)
    (close : Site → Site → Prop) (peak : Time) :=
  ∃ a, reach peak a ∧ ∀ t, ∃ b, reach t b ∧ close a b

theorem zero {Time Site : Type} (reach : Time → Site → Prop) (peak : Time) :
    works reach Eq peak ↔ ∃ a, ∀ t, reach t a := by
  constructor
  · rintro ⟨a, _, h⟩
    refine ⟨a, fun t => ?_⟩
    obtain ⟨b, hb, rfl⟩ := h t
    exact hb
  · rintro ⟨a, h⟩
    exact ⟨a, h peak, fun t => ⟨a, h t, rfl⟩⟩

-- Conditional on conservative area bounds. S counts bases requiring
-- a switch. F counts those requiring a shift farther than 1 km.
theorem majority (total s f : Nat) (hs : 6598 * total ≤ 10000 * s)
    (hf : 10000 * f ≤ 2924 * total) (pos : 0 < total) :
    2 * (s - f) > s := by omega
end Neighbours
