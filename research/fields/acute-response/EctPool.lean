import Std
namespace EctPool
-- BF vs right unilateral, lower exit proportion versus higher proportion
-- of exits explicitly linked to cognitive or other adverse effects per arm.
theorem crossed : 21*77 < 21*81 ∧ (5+3)*77 > (3+1)*81 := by decide

-- Adding four of the thirteen other/unknown unilateral exits suffices
-- to overturn the second comparison if no extra BF cases are added.
theorem tipping (k : Nat) : (4+k)*81 > 8*77 ↔ 4 ≤ k := by omega
end EctPool
