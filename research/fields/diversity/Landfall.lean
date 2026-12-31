-- Units of ten years before present. Larger ages are earlier.
-- A split can precede entry by at most 'lead' units.
theorem crossing_delay (split entry lead : Nat)
    (low : 5991 ≤ split) (prior : split ≤ entry + lead)
    (recent : entry ≤ 5050) : 941 ≤ lead := by omega

-- With a single P-bearing founding crossing and this root-age ceiling.
theorem older_crossing (root entry : Nat) (ceiling : root ≤ 6344)
    (older : 6500 ≤ entry) : root + 156 ≤ entry := by omega

-- Earlier landfall remains possible if the P-bearing movement is later.
theorem two_movements (first : Nat) (early : 6500 ≤ first) :
    ∃ later : Nat, 5991 ≤ later ∧ later ≤ 6344 ∧ later < first := by
  exact ⟨6000, by omega⟩
