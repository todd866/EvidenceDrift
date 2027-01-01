namespace HubHoldout
-- When a held-out band's centred cross product is negative, any
-- positive transferred slope hurts compared with no spatial contrast.
theorem transfer (s cross norm slope : Int) (pos : 0 < slope)
    (neg : cross < 0) (hn : 0 ≤ norm) :
    s < s - slope * (2 * cross - slope * norm) := by
  have a := Int.mul_nonneg (Int.le_of_lt pos) hn
  have b := Int.mul_pos pos (show 0 < slope * norm - 2 * cross by omega)
  rw [← Int.neg_sub (slope * norm) (2 * cross), Int.mul_neg]
  omega
end HubHoldout
