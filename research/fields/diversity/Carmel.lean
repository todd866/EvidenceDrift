namespace Carmel

-- Units of common travel cost. Both origin-to-stop and stop-to-any-shore
-- distances change by at most d for two stops linked at cost d.
theorem detour_bound (qa qb a b d direct : Int)
    (toA : qa ≤ qb + d) (toB : qb ≤ qa + d)
    (fromA : a ≤ b + d) (fromB : b ≤ a + d) :
    let difference := (qa + a - direct) - (qb + b - direct)
    (-2)*d ≤ difference ∧ difference ≤ 2*d := by
  dsimp
  omega

-- Upper limb / head and upper limb / metapodials give opposite
-- B1 versus B3 comparisons. Entries in quarter animal units.
theorem change_of_reference :
    10 * 34 > 8 * 24 ∧ 10 * 13 < 8 * 17 := by decide
end Carmel
