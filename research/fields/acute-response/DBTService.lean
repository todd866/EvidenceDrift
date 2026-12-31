namespace DBTService

-- The same paired participants, with positives retained, lost and gained.
theorem bound (both lost gained : Nat)
    (pre : both + lost = 124) (post : both + gained = 137) :
    gained = lost + 13 ∧ 169 ≤ 13 * (gained + lost) ∧
    169 * 1000 < 13635 * (gained + lost) := by omega

-- Allow one unpaired baseline observation of either status.
-- No ordinary statistic rounds to 13.64, with or without continuity correction.
theorem missingOne (both lost gained u c : Nat) (hu : u ≤ 1) (hc : c ≤ 1)
    (pre : both + lost + u = 124) (post : both + gained = 137) :
    let r := (gained - lost - c)^2 * 1000
    r < 13635 * (gained + lost) ∨ 13645 * (gained + lost) ≤ r := by
  have h : gained - lost - c = 12 ∨ gained - lost - c = 13 ∨
      gained - lost - c = 14 := by omega
  dsimp
  rcases h with h | h | h <;> rw [h] <;> omega
end DBTService
