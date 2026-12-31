namespace RankLoss

theorem order_preserved (m intercept x y : Nat) (hm : 0 < m) :
    m*x+intercept < m*y+intercept ↔ x < y := by
  rw [Nat.add_lt_add_iff_right]
  exact Nat.mul_lt_mul_left hm

def sq (a b : Int) := (a-b)*(a-b)

-- Two observed rates of 41 and 40. Better squared error can reverse
-- the preferred clinic while the observed rates remain fixed.
theorem reversal : (41 : Int) > 40 ∧ (55 : Int) > 50 ∧ (40 : Int) < 41 ∧
    sq 40 41 + sq 41 40 < sq 55 41 + sq 50 40 := by decide
end RankLoss
