import Std
-- Any shared integer rate within e of both rounded estimates requires
-- a tolerance of at least half the gap. This checks no sampling model.
theorem window_gap (a b r e : Nat) (ha : a ≤ r + e) (hb : r ≤ b + e) :
    a ≤ b + 2 * e := by omega

theorem observed_window_gap (r e : Nat) (ha : 249 ≤ r + e) (hb : r ≤ 91 + e) :
    79 ≤ e := by
  have := window_gap 249 91 r e ha hb
  omega
