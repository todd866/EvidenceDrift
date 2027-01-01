-- Partition a pair's season by individual attendance.
theorem aloneBound (a b both shared onlyA onlyB days : Nat)
    (pa : a = both + onlyA) (pb : b = both + onlyB)
    (capacity : both + onlyA + onlyB ≤ days) (subset : shared ≤ both) :
    onlyA + onlyB + 2 * shared ≤ a + b ∧
    onlyA + onlyB + a + b ≤ 2 * days ∧
    a ≤ b + (onlyA + onlyB) ∧ b ≤ a + (onlyA + onlyB) := by omega

theorem focalBound (both onlyA onlyB : Nat)
    (pa : 28 = both + onlyA) (pb : 28 = both + onlyB)
    (subset : 7 ≤ both) :
    onlyA = onlyB ∧ onlyA + onlyB ≤ 42 := by omega
