import Std
namespace Obsidian

-- In each bin there must be enough material to cover the largest
-- retained count from any layer. All layers have the same total here.
theorem feasible (a b c total : Nat) :
    (∃ x y z : Nat, x + y + z = total ∧ a ≤ x ∧ b ≤ y ∧ c ≤ z) ↔
      a + b + c ≤ total := by
  constructor
  · rintro ⟨x,y,z,h,ha,hb,hc⟩
    omega
  · intro h
    exact ⟨a,b,total-a-b,by omega,by omega,by omega,by omega⟩

-- With N units retained per layer and each pixel worth N/1114 units,
-- multiply by 1114 throughout to avoid division.
theorem three (n total : Nat) :
    (∃ x y z : Nat, x+y+z = 1114*total ∧ 329*n ≤ x ∧ 631*n ≤ y ∧ 434*n ≤ z) ↔
    1394*n ≤ 1114*total := by
  rw [feasible]
  omega

example : 2279*26 ≤ 1114*100 ∧ 1114*100 < 2279*49 := by decide
end Obsidian
