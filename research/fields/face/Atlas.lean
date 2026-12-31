import Std
namespace Atlas

-- Capacities at first eye touch in common discrete work units.
-- With depth increasing posteriorly each capacity is nondecreasing.
-- The endpoints suffice even if intermediate positions are uncountable.
theorem robust {α : Type} (positions : α → Prop) (front back : α)
    (hf : positions front) (hb : positions back)
    (old new : α → Nat) (energy : Nat)
    (bounds : ∀ i, positions i → old i ≤ old back ∧ new front ≤ new i) :
    (∀ i, positions i → old i < energy ∧ energy ≤ new i) ↔
      old back < energy ∧ energy ≤ new front := by
  constructor
  · intro h
    exact ⟨(h back hb).1, (h front hf).2⟩
  · intro h i hi
    exact ⟨Nat.lt_of_le_of_lt (bounds i hi).1 h.1, Nat.le_trans h.2 (bounds i hi).2⟩
end Atlas
