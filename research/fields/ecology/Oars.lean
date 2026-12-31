import Std
namespace Oars
-- For an equal-length replacement, compare round-trip minutes times
-- 13, using a one-way segment length in metres. Clear the factor 1000.
theorem crossing (m : Nat) :
    390000 + 400*m < 585*m ↔ 78000 < 37*m := by omega

theorem slower_return (m : Nat) :
    390000 + 500*m < 585*m ↔ 78000 < 17*m := by omega

-- Denying the fleet removes the combined options precisely where
-- there is a water itinerary and no walking itinerary.
theorem dependence (foot boat : Prop) :
    ((foot ∨ boat) ∧ ¬foot) ↔ (boat ∧ ¬foot) := by
  constructor
  · intro ⟨h,n⟩
    exact ⟨h.resolve_left n,n⟩
  · intro ⟨b,n⟩
    exact ⟨Or.inr b,n⟩
end Oars
