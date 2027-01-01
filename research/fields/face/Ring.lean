namespace Ring
-- An ordered pair of observations shares zero, one or two people.
-- Subtract one copy exactly when the unordered matchup repeats.
theorem overlap (shared : Nat) (bound : shared ≤ 2) :
    shared - (if shared = 2 then 1 else 0) =
    (if shared = 0 then 0 else 1) := by
  split <;> split <;> omega

-- In a common linear model with intercept the weights for a slope sum to zero.
-- Here w, k and d are weighted sums for wins, KO losses and remaining losses.
theorem splitLoss (w k d : Int) (balance : w + k + d = 0) :
    w = -k - d := by omega
end Ring
