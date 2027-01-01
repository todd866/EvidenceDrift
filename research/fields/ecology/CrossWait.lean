namespace CrossWait

-- Totals over 1,000 runs and twice the rank counts over 1,000,000
-- cross-sample pairs. Half of ties are credited to either side.
theorem reversal : 60664 < 128742 ∧ 2*545962 + 1 > 1000000 := by decide

-- Capping the wait at 100 and at 200 changes the ordering.
theorem horizon : 46868 > 46524 ∧ 52935 < 64855 := by decide

-- The effect of one more round on the capped wait.
theorem increment (t d : Nat) :
    min t (d+1) = min t d + (if d < t then 1 else 0) := by
  split <;> omega
end CrossWait
