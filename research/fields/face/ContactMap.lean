import Std
namespace ContactMap

-- In fixed-point units, trading material up in marginal gain cannot lower
-- the linearised total when the same amount is exchanged.
theorem exchange (lo hi q : Nat) (h : lo ≤ hi) :
    lo*q ≤ hi*q := Nat.mul_le_mul_right q h

-- A fraction of the reaction borne by engaged bone cannot exceed the total.
theorem share (bone other eye total : Nat)
    (balance : total = bone + other + eye) : bone ≤ total := by omega
end ContactMap
