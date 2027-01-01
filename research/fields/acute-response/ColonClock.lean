import Std

namespace ColonClock

-- Scaled integer variables: w in [0,q], d in [-cap,cap].
theorem box (r w q : Int) (hw : 0 ≤ w) (hq : w ≤ q) :
    min 0 r * q ≤ r * w := by
  by_cases h : 0 ≤ r
  · rw [show min 0 r = 0 by omega, Int.zero_mul]
    exact Int.mul_nonneg h hw
  · have hn : r ≤ 0 := by omega
    rw [show min 0 r = r by omega]
    exact Int.mul_le_mul_of_nonpos_left hn hq

theorem edge (p d cap : Int) (hl : -cap ≤ d) (hu : d ≤ cap) :
    -(max p (-p) * cap) ≤ p * d := by
  by_cases h : 0 ≤ p
  · rw [show max p (-p) = p by omega, ← Int.mul_neg]
    exact Int.mul_le_mul_of_nonneg_left hl h
  · rw [show max p (-p) = -p by omega, Int.neg_mul, Int.neg_neg]
    exact Int.mul_le_mul_of_nonpos_left (by omega) hu

-- For a rate p/q, a verified lower bound forbids a negative score
-- up to the break-even ratio. Computing the certificate is external.
theorem threshold (p q score : Int)
    (cert : 2964575*q - 17474754*p ≤ score)
    (slow : 17474754*p ≤ 2964575*q) : 0 ≤ score := by omega

#print axioms box
#print axioms edge
#print axioms threshold
end ColonClock
