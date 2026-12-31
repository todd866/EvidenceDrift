namespace ClinicLearning

-- Each selector gives a clinic weight 0, 1/2 or 1. Scores are doubled.
def value (w a b : Int) := w*a+(2-w)*b

theorem difference (u v a b : Int) :
    value u a b - value v a b = (u-v)*(a-b) := by
  unfold value
  simp only [Int.sub_mul, Int.mul_sub]
  omega

theorem opposing {a b c d : Int} (h : a < b) (k : d < c) :
    value 2 a b < value 0 a b ∧ value 2 c d > value 0 c d := by
  unfold value
  omega
end ClinicLearning
