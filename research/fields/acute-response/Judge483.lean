namespace Judge483

-- Within Manchester-positive episodes x repeat and y do not repeat
-- among those also rated high. Establish bounds without assuming independence.
theorem separation (x y : Nat)
    (xr : 103 ≤ x) (xt : x ≤ 107) (yn : y ≤ 121) :
    103 * (x + y) ≤ 224 * x ∧
    150 * (141 - x) ≤ 38 * (271 - y) := by omega

theorem selfRating (x y : Nat)
    (xr : 97 ≤ x) (yn : y ≤ 125) :
    97 * (x + y) ≤ 222 * x ∧
    146 * (141 - x) ≤ 44 * (271 - y) := by omega

theorem overlapBounds (x : Nat) (h : 141 + 107 ≤ 145 + x) : 103 ≤ x := by omega
end Judge483
