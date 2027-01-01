import Std
namespace IslandWork

-- P = frequency per thousand. K = fraction of women diving, in tenths.
-- U = required diver-only coefficient in thousandths, rounded up.
-- For target s=21/1000, the cleared one-step condition is
-- K * U * (1000000 - 21 * P) >= 420000000.
theorem one_in_ten (p u : Nat) (lo : 235 ≤ p) (hi : p ≤ 330) (hu : u ≤ 422) :
    u * (1000000 - 21*p) < 420000000 := by
  have b : 1000000 - 21*p ≤ 995065 := by omega
  have h := Nat.mul_le_mul hu b
  omega

theorem sufficient (p : Nat) (hi : p ≤ 330) :
    420000000 ≤ 423 * (1000000 - 21*p) := by omega
end IslandWork

-- Neutral transmission with a tenth of households in the core.
-- a and b are the two starting frequencies in common units.
-- m is the per cent of fathers drawn from the island pool.
-- The two next frequencies are scaled by 2000.
namespace IslandFlow
def nextCore (a b m : Int) := 2000*a - 9*m*(a-b)
def nextOther (a b m : Int) := 2000*b + m*(a-b)
theorem conserved (a b m : Int) :
    nextCore a b m + 9 * nextOther a b m = 2000 * (a + 9*b) := by
  unfold nextCore nextOther
  rw [Int.mul_assoc]
  omega
theorem gap (a b m : Int) :
    nextCore a b m - nextOther a b m = (2000-10*m)*(a-b) := by
  unfold nextCore nextOther
  rw [Int.sub_mul, Int.mul_sub 2000, Int.mul_assoc, Int.mul_assoc]
  omega
end IslandFlow
