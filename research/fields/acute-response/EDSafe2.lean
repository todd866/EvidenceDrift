namespace EDSafe2

theorem implementation : 213 * 1030 > 216 * 967 := by decide
theorem reciprocal :
    17 * (216 * 764 - 117 * 1030) < 1030 * 764 ∧
    1030 * 764 ≤ 18 * (216 * 764 - 117 * 1030) := by decide

theorem tipping (extra : Nat) :
    216 * 764 ≤ (117 + extra) * 1030 ↔ 44 ≤ extra := by omega

-- Even the smallest possible baseline union exceeds the largest
-- maintenance union as a proportion of index encounters.
theorem unionDirection (b m : Nat) (hb : 52 ≤ b) (hm : m ≤ 25 + 3) :
    m * 1030 < b * 764 := by omega
end EDSafe2
