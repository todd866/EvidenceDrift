import Std

namespace SerumDecision

-- Net change on moving from four markers to all markers, in units
-- multiplied by 320 * 29. A newly detected case is worth b and a
-- newly flagged negative costs c. Negative counts are transported
-- to either the reference or the benign stratum.
def referenceGain (p n b c : Int) : Int :=
  29 * p * b * (196 - 89) - 320 * n * c * (138 - 138)

def benignGain (p n b c : Int) : Int :=
  29 * p * b * (196 - 89) - 320 * n * c * (20 - 9)

theorem switch (p n b c : Int) (hp : 0 < p) (hb : 0 < b)
    (h : 3103 * p * b < 3520 * n * c) :
    0 < referenceGain p n b c ∧ benignGain p n b c < 0 := by
  unfold referenceGain benignGain
  have pos := Int.mul_pos hp hb
  have m : 29 * p * b * (196 - 89) = 3103 * p * b := by
    rw [Int.mul_right_comm _ b, Int.mul_right_comm 29 p]
    rfl
  have k : 320 * n * c * (20 - 9) = 3520 * n * c := by
    rw [Int.mul_right_comm _ c, Int.mul_right_comm 320 n]
    rfl
  rw [m, k]
  simp only [Int.sub_self, Int.mul_zero, Int.sub_zero]
  exact ⟨Int.mul_pos (Int.mul_pos (by decide) hp) hb, by omega⟩

example : 0 < referenceGain 1 9 9 1 ∧ benignGain 1 9 9 1 < 0 := by decide
end SerumDecision
#print axioms SerumDecision.switch
