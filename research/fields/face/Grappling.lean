import Std
namespace Grappling
-- With nonnegative category counts and no cancelling edits, every
-- feasible KO count lies in the reported interval, and vice versa.
theorem edits (total k s d x : Int) (_ht : 0 ≤ total) (hk : 0 ≤ k)
    (hs : 0 ≤ s) (hd : 0 ≤ d) :
    (∃ y z : Int, 0 ≤ x ∧ 0 ≤ y ∧ 0 ≤ z ∧ x+y+z=total ∧
        ((x ≤ k ∧ y ≤ s ∧ z ≤ d) ∨ (k ≤ x ∧ s ≤ y ∧ d ≤ z))) ↔
    max 0 (k+min (total-k-s-d) 0) ≤ x ∧
    x ≤ min total (k+max (total-k-s-d) 0) := by
  constructor
  · rintro ⟨y,z,h⟩
    omega
  · intro h
    by_cases small : total ≤ k+s+d
    · exact ⟨min s (total-x), total-x-min s (total-x), by omega⟩
    · exact ⟨s,total-x-s,by omega⟩
end Grappling
