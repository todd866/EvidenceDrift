namespace DiverHip
-- Each group mean has rounding error at most half a thousandth.
-- pre and post are the two gaps in millionths of a gram per square cm.
theorem share (pre post : Nat)
    (a : 164000 ≤ pre) (b : pre ≤ 166000)
    (c : 24000 ≤ post) (d : post ≤ 26000) :
    69 * (16 * pre + 45 * post) < 100 * (16 * pre) ∧
    100 * (16 * pre) < 72 * (16 * pre + 45 * post) := by omega

-- In a binary additive model, 22 extra farmers among 61 people.
theorem farm (gap effect : Nat) (lo : 61000 ≤ gap) (hi : gap ≤ 63000)
    (alone : 61 * gap = 22 * effect) :
    169000 < effect ∧ effect < 175000 := by omega
end DiverHip
