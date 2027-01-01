-- Relative changes in Perna vs Burnupena from BOS One and Two to SMONE.
-- If the same unobserved positive multiplier occurs in both ratios it
-- cancels. The remaining factors must differ by more than two.
def countNum : Nat := 82*25
def countDen : Nat := 10*64
def massNum : Nat := 45380*6680
def massDen : Nat := 1111*41900

theorem discrepancy : massNum * countDen > 2 * countNum * massDen := by decide

theorem scaledDiscrepancy (k : Nat) (hk : k > 0) :
    k * (massNum * countDen) > k * (2 * countNum * massDen) := by
  exact Nat.mul_lt_mul_of_pos_left discrepancy hk
