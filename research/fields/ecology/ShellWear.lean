namespace ShellWear

-- Give each line descriptor weight w and each other descriptor weight u.
-- Sand on limestone matches flax in 5 line fields and 1 other field.
-- Wood matches in 3 line fields and 6 others.
theorem ranking (w u : Nat) :
    5*w + u > 3*w + 6*u ↔ 2*w > 5*u := by omega

-- For a fixed number of visible ornaments, unconstrained invisible
-- use permits any greater total. This assumes no false positives.
theorem hiddenUse (visible total : Nat) (bound : visible ≤ total) :
    ∃ hidden : Nat, visible + hidden = total := by
  exact ⟨total-visible, by omega⟩

end ShellWear
