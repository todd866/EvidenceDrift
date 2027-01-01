-- Clear the observed crew fraction 8345/20514 on extra kilograms.
def minority (kg : Nat) : Prop :=
  2 * (22531 * 20514 + 8345 * kg) < (40103 + kg) * 20514

theorem crossingKg (kg : Nat) : minority kg ↔ 26603 ≤ kg := by
  unfold minority
  omega

theorem variableSize (n kg : Nat) (lo : 6178*n ≤ kg) (hi : kg ≤ 7798*n) :
    (n ≤ 3 → ¬minority kg) ∧ (5 ≤ n → minority kg) := by
  rw [crossingKg]
  omega
