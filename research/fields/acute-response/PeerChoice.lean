import Std

namespace PeerChoice

-- Hypothetical linked, complete, binary responses. No interview counts inferred.
def feasible (n a b both : Nat) : Prop :=
  ∃ onlyA onlyB neither : Nat,
    both + onlyA = a ∧ both + onlyB = b ∧
    both + onlyA + onlyB + neither = n

theorem sharp (n a b both : Nat) :
    feasible n a b both ↔ a + b - n ≤ both ∧ both ≤ min a b := by
  constructor
  · rintro ⟨x, y, z, h, i, j⟩
    omega
  · intro h
    exact ⟨a - both, b - both, n + both - (a + b), by omega, by omega, by omega⟩

-- Every sequence of perceived session choices fits the same completed schedule.
structure History (n : Nat) where
  choice : Fin n → Bool
  controlsEnding : Bool

def count {n : Nat} (_ : History n) := n

theorem noDecoder (n : Nat) (f : Nat → Bool) :
    ∃ h : History n, f (count h) ≠ h.controlsEnding := by
  exact ⟨⟨fun _ => true, !(f n)⟩, by simp [count]⟩

end PeerChoice
