import Std

-- Differences in tenths of a percentage point. Bound numerator
-- and denominator independently, allowing ±1 tenth per difference.
-- Multiplication by a common denominator eliminates rational division.
theorem male_eye_nose (t d : Nat) (hd : 0 < d)
    (eye : 50*d ≤ 67*t) (nose : 166*t ≤ 100*d) : False := by omega

theorem female_nose_mouth (t d : Nat) (hd : 0 < d)
    (nose : 98*d ≤ 114*t) (mouth : 75*t ≤ 50*d) : False := by omega

-- ANB = SNA - SNB for consistent directed angles.
theorem angle_change (a b c d : Int) :
    (c-d) - (a-b) = (c-a) - (d-b) := by omega
