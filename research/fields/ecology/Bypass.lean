import Std
namespace Bypass
-- A shore group is disconnected exactly if every supporting outlet
-- is closed. Enlarging the available set can only weaken exclusion.
def loses {α : Type} (options denied : α → Prop) : Prop :=
  ∀ x, options x → denied x

theorem longer {α : Type} (short long denied : α → Prop)
    (includeShort : ∀ x, short x → long x) (h : loses long denied) :
    loses short denied := fun x hx => h x (includeShort x hx)

-- Closure decisions already made outside future groups can be forgotten.
theorem forget {α : Type} (future group a b : α → Prop)
    (subset : ∀ x, group x → future x)
    (agree : ∀ x, future x → (a x ↔ b x)) :
    loses group a ↔ loses group b :=
  ⟨fun h x hx => (agree x (subset x hx)).mp (h x hx),
   fun h x hx => (agree x (subset x hx)).mpr (h x hx)⟩

theorem threshold (loss : Nat → Nat) (ordered : ∀ i j, i ≤ j → loss i ≤ loss j)
    (ten : loss 10 ≤ 4731) (eleven : 5166 ≤ loss 11) (k : Nat) :
    5000 ≤ loss k ↔ 11 ≤ k := by
  constructor
  · intro h
    by_cases small : k ≤ 10
    · have := ordered k 10 small
      omega
    · omega
  · intro h
    have := ordered 11 k h
    omega
end Bypass
