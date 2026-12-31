import Std
namespace Roots

-- A common preparation requirement can erase both options on a two-food day.
def meal (canPrepare first second : Bool) : Bool :=
  (canPrepare && first) || (canPrepare && second)

theorem shared (c a b : Bool) :
    meal c a b = (c && (a || b)) := by
  cases c <;> cases a <;> cases b <;> decide

-- Every round has the two core species. One round has only them.
-- A deletion covering any full round must cover that lean round, and conversely.
theorem bottleneck {Round Food : Type} (present : Round → Food → Prop)
    (lean : Round) (x y : Food)
    (alwaysX : ∀ r, present r x) (alwaysY : ∀ r, present r y)
    (only : ∀ f, present lean f → f = x ∨ f = y) (lost : Food → Prop) :
    (∃ r, ∀ f, present r f → lost f) ↔ lost x ∧ lost y := by
  constructor
  · rintro ⟨r, h⟩
    exact ⟨h x (alwaysX r), h y (alwaysY r)⟩
  · rintro ⟨hx, hy⟩
    refine ⟨lean, ?_⟩
    intro f hf
    rcases only f hf with rfl | rfl
    · exact hx
    · exact hy
end Roots
