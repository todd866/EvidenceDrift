namespace Targets

-- For each band compare direct presentations with the band-wide rate
-- minus a common margin, rounded down to a convenient rational lower bound.
theorem resultsReading (l h x y : Nat) (size : l + h = 1059)
    (routed : x + y = 424) :
    1000*x < 401*l ∨ 1000*y < 560*h := by omega

theorem methodsReading (l h x y : Nat) (size : l + h = 1046)
    (routed : x + y = 411) :
    1000*x < 393*l ∨ 1000*y < 559*h := by omega

theorem margins :
    516*6572 ≤ 1000*3397 ∧ 675*4327 ≤ 1000*2924 ∧
    497*6315 ≤ 1000*3140 ∧ 659*4126 ≤ 1000*2723 := by decide

-- a direct and b other severe cases are removed from the denominator.
theorem target (a b : Nat) (ha : a ≤ 648) (_hb : b ≤ 272) (keep : a+b < 920) :
    9*(920-a-b) ≤ 10*(648-a) ↔ 1800+a ≤ 9*b := by omega

theorem minimum (a b : Nat) (pass : 1800+a ≤ 9*b) : 200 ≤ a+b := by omega

theorem nested (fp : Nat) (lo : 11628 ≤ fp) (hi : fp ≤ 13990) :
    12456 ≤ 828+fp ∧ 828+fp ≤ 14818 := by omega

end Targets
