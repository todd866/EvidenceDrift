import Std
namespace PairedScreen

-- b is positive on both, x and y on just one. Counts may be scaled weights.
theorem cancellation (b x y : Nat) :
    x+y = (b+x-(b+y)) + (b+y-(b+x)) + 2*min x y := by omega

-- If 2/3 or less of each positive set is shared, at most half
-- of the union is shared. The converse need not hold.
theorem union_bound (b x y : Nat)
    (a : 3*b ≤ 2*(b+x)) (c : 3*b ≤ 2*(b+y)) :
    2*b ≤ b+x+y := by omega

-- Matching both prevalence counts admits the entire feasible intersection.
theorem same_rate (n k b : Nat) :
    (∃ x y z : Nat, b+x = k ∧ b+y = k ∧ b+x+y+z = n) ↔
      b ≤ k ∧ 2*k ≤ n+b := by
  constructor
  · rintro ⟨x,y,z,_,_,_⟩
    omega
  · intro h
    exact ⟨k-b,k-b,n+b-2*k,by omega,by omega,by omega⟩
end PairedScreen
