namespace QafClock

-- A shallower horizon appears older than a deeper one. If both estimates
-- can be moved by at most r, the observed gap cannot exceed 2r.
theorem necessary (shallow deep x y r : Int)
    (s : shallow ≤ x + r) (d : y ≤ deep + r) (order : x ≤ y) :
    shallow - deep ≤ 2*r := by omega

-- For a pair alone the bound is sharp, allowing a tie.
theorem sufficient (shallow deep r : Int) (hr : 0 ≤ r)
    (gap : shallow - deep ≤ 2*r) :
    ∃ x y : Int, shallow - r ≤ x ∧ x ≤ shallow + r ∧
      deep - r ≤ y ∧ y ≤ deep + r ∧ x ≤ y := by
  exact ⟨shallow - r, deep + r, by omega⟩
end QafClock
