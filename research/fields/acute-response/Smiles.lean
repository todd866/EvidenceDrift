import Std

-- Scores and SDs scaled by 100, squared deviations by 10000.
-- If r patients are at least gap below the mean, their contribution
-- alone must fit inside (n-1) times the squared sample SD.
theorem impossible (r df gap sd maxSD minGap : Nat)
    (lo : minGap ≤ gap) (hi : sd ≤ maxSD)
    (bad : df*(maxSD*maxSD) < r*(minGap*minGap)) :
    ¬ r*(gap*gap) ≤ df*(sd*sd) := by
  intro fits
  have a := Nat.mul_le_mul_left r (Nat.mul_le_mul lo lo)
  have b := Nat.mul_le_mul_left df (Nat.mul_le_mul hi hi)
  exact (Nat.not_le_of_lt bad) (Nat.le_trans a (Nat.le_trans fits b))

theorem diet (gap sd : Nat) (lo : 475 ≤ gap) (hi : sd ≤ 115) :
    ¬ 10*(gap*gap) ≤ 30*(sd*sd) :=
  impossible 10 30 gap sd 115 475 lo hi (by decide)

theorem support (gap sd : Nat) (lo : 1045 ≤ gap) (hi : sd ≤ 125) :
    ¬ 2*(gap*gap) ≤ 24*(sd*sd) :=
  impossible 2 24 gap sd 125 1045 lo hi (by decide)
