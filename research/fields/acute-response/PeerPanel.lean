import Std
namespace PeerPanel
-- Conditional on all 26 answering one 1-5 item with a reported mean of 4.4.
-- High = rating 4 or 5. Low ratings can contribute at most three each.
theorem high (h l score : Nat) (n : h+l=26)
    (cap : score ≤ 5*h+3*l) (rounded : 435*26 ≤ 100*score) :
    18 ≤ h := by omega

-- 18 fives + 8 threes, or 10 fives + 16 fours, both give 114.
-- Other 38 unobserved, so either side of a majority remains possible.
theorem ambiguity : 18*5+8*3 = 114 ∧ 10*5+16*4 = 114 ∧
    435*26 ≤ 100*114 ∧ 100*114 < 445*26 ∧ 18*2 < 64 ∧ (26+38)*2 > 64 := by decide

-- Four-week full arm living situation: 2.63 cannot be the nearest
-- hundredth of a raw integer sum averaged over 33 people.
theorem fullSum (t : Nat) (lo : 525*33 ≤ 200*t) (hi : 200*t ≤ 527*33) :
    False := by omega
end PeerPanel
