-- A signed force is the thrust needed to maintain a chosen speed.
-- Count positive thrust only, in arbitrary integral units.
def thrust (d a : Int) := max 0 d + max 0 a

theorem support_bound (d a s : Int) (support : 0 ≤ s) :
    -s ≤ thrust (d+s) (a-s) - thrust d a ∧
    thrust (d+s) (a-s) - thrust d a ≤ s := by
  unfold thrust
  omega

theorem both_active (d a s : Int) (support : 0 ≤ s)
    (down : 0 ≤ d) (up : s ≤ a) :
    thrust (d+s) (a-s) = thrust d a := by
  unfold thrust
  omega

theorem both_extremes (s : Int) (support : 0 ≤ s) :
    thrust (s+s) (0-s) - thrust s 0 = s ∧
    thrust (-s+s) (2*s-s) - thrust (-s) (2*s) = -s := by
  unfold thrust
  omega
