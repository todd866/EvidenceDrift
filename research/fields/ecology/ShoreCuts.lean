-- If every split is crossed at least k times, fewer than k losses
-- leave a crossing for every split. Counts refer to cells, not pairs.
theorem crossing_remains (before lost left : Nat → Nat) (k : Nat)
    (bound : ∀ s, k ≤ before s) (loss : ∀ s, lost s < k)
    (account : ∀ s, before s = lost s + left s) :
    ∀ s, 0 < left s := by
  intro s
  have := bound s
  have := loss s
  have := account s
  omega

theorem all_lost (before lost left : Nat) (account : before = lost + left)
    (h : lost = before) : left = 0 := by omega
