-- Common fixed-point units. a,b,c are original estimates. x,y,z
-- are adjusted estimates, u the risk in the unclassified group.
theorem necessaryMovement (a b c x y z u d : Nat)
    (hx : a ≤ x+d) (hy : b ≤ y+d) (hz : z ≤ c+d)
    (mix : 28*z = 11*x + 11*y + 6*u) :
    11*a + 11*b ≤ 28*c + 50*d := by
  omega
