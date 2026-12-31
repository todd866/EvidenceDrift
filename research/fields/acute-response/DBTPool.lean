namespace DBTPool

-- Missing 6-month binary endpoints in the US row of NICE Figure 7.
theorem tipping (a b : Nat) (ha : a ≤ 14) (hb : b ≤ 22) :
    (41+b)*86 ≤ (33+a)*87 ↔ b+8 ≤ a := by omega

-- The same trial risks do not ensure the same benefit when transported.
-- At p=142/1000, compare p*RR with p*OR/(1-p+p*OR).
theorem transport :
    142 * (33 * 24) * (72 * 41) * 1000 <
    142 * (33 * 65) * (858 * (39 * 41) + 142 * (33 * 24)) := by decide
end DBTPool
