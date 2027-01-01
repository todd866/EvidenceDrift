theorem nonPreferredReach (preferred other : Nat)
    (partition : preferred + other = 89) (limit : preferred ≤ 11) :
    78 ≤ other := by omega

-- Even the lower rounding edges contradict a pooled 245/718 reading.
theorem incompatiblePooling (p q x y : Nat)
    (rows : p + q = 718) (hits : x + y = 245)
    (preferred : 123*p ≤ 200*x) (other : 69*q ≤ 200*y) :
    False := by omega
