import Std

namespace TbState

-- All coordinates oriented so larger is better. The three supplied bounds
-- need only be upper bounds. No assumption of independent measurements.
theorem simultaneous {Visit : Type} (x y z : Visit → Int) (a b c : Int)
    (hx : ∀ i, x i ≤ a) (hy : ∀ i, y i ≤ b) (hz : ∀ i, z i ≤ c) :
    (∃ i, x i + y i + z i = a + b + c) ↔
    (∃ i, x i = a ∧ y i = b ∧ z i = c) := by
  constructor
  · rintro ⟨i, hi⟩
    have := hx i
    have yi := hy i
    have zi := hz i
    exact ⟨i, by omega, by omega, by omega⟩
  · rintro ⟨i, h, k, l⟩
    exact ⟨i, by omega⟩

#print axioms simultaneous
end TbState
