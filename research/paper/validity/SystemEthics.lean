import Std
namespace SystemEthics

-- A reduced decision rule is exact on every full state precisely when
-- the full decision is constant on each set of indistinguishable states.
theorem factor {X S : Type} (observe : X → S) (decision : X → Bool) :
    (∃ rule : S → Bool, ∀ x, rule (observe x) = decision x) ↔
      ∀ x y, observe x = observe y → decision x = decision y := by
  constructor
  · rintro ⟨rule, h⟩ x y e
    rw [← h x, ← h y, e]
  · intro h
    classical
    refine ⟨fun s => decide (∃ y, observe y = s ∧ decision y = true), ?_⟩
    intro x
    cases hx : decision x with
    | true => exact decide_eq_true ⟨x,rfl,hx⟩
    | false =>
      apply decide_eq_false
      rintro ⟨y, e, hy⟩
      have contra := h y x e
      simp [hy,hx] at contra

-- Removing a restriction on states cannot repair a pair already lost
-- by a projection. Conversely a new observation may distinguish it.
theorem witness {X S : Type} (observe : X → S) (decision : X → Bool)
    (x y : X) (same : observe x = observe y) (different : decision x ≠ decision y) :
    ¬ ∃ rule : S → Bool, ∀ z, rule (observe z) = decision z := by
  intro exactRule
  exact different ((factor observe decision).mp exactRule x y same)

-- Toy threshold only. No clinical eligibility or legal rule is assumed.
def choose (b : Nat × Nat) : Bool := decide (b.2 > b.1)

theorem omittedEffects :
    ¬ ∃ rule : Nat → Bool, ∀ z : Nat × Nat, rule z.1 = choose z := by
  exact witness Prod.fst choose (2,1) (2,3) rfl (by decide)

-- Even two independent inputs can admit a sufficient one-bit summary
-- for this fixed threshold. Changing the threshold may break it.
theorem changedThreshold :
    ¬ ∃ rule : Bool → Bool, ∀ z : Nat × Nat, rule (choose z) = decide (z.2 > 2*z.1) := by
  exact witness choose (fun z => decide (z.2 > 2*z.1)) (2,3) (2,5) rfl (by decide)

#print axioms factor
#print axioms witness
#print axioms omittedEffects
#print axioms changedThreshold
end SystemEthics
