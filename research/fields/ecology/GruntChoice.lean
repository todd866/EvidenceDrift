-- Margins alone require at least four moves away. The observed four
-- changes force all of them to go in the same direction.
theorem moves (both away toward neither : Nat)
    (n : both + away + toward + neither = 12)
    (a : both + away = 10) (f : both + toward = 6) :
    4 ≤ away ∧ (away + toward = 4 →
      both = 6 ∧ away = 4 ∧ toward = 0 ∧ neither = 2) := by omega

-- Cross-multiply doubled tail probabilities at the 1/20 boundary.
theorem comparison :
    2 * 23 * 20 < 1000 ∧
    2 * (6222528 + 1255392 + 117504) * 20 > 495 * 3^12 := by decide
