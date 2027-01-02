import Std

namespace DecisionCurve

-- For threshold p/q in [0,1), multiply net benefit by N*(q-p).
def score (tp referred p q : Int) := tp*q - referred*p

theorem lowHigh (p q : Int) :
    score 590 936 p q > score 562 763 p q ↔ 173*p < 28*q := by
  unfold score
  omega

theorem lowAll (p q : Int) :
    score 590 936 p q > score 623 2055 p q ↔ 33*q < 1119*p := by
  unfold score
  omega

theorem lowWins (p q : Int)
    (left : 33*q < 1119*p) (right : 173*p < 28*q) :
    score 590 936 p q > score 623 2055 p q ∧
    score 590 936 p q > score 589 942 p q ∧
    score 590 936 p q > score 562 763 p q ∧
    score 590 936 p q > 0 := by
  unfold score
  omega

theorem temporalSwitch :
    score 293 464 15 100 > score 273 360 15 100 ∧
    score 297 472 15 100 < score 289 403 15 100 ∧
    score 590 936 15 100 > score 562 763 15 100 := by decide

-- Hidden significant cancers: x in low-only referrals, y in MRI-only.
theorem sensitivity (x y : Int) :
    score (590+x) 936 10 100 < score (589+y) 942 10 100 ↔ y ≥ x+2 := by
  unfold score
  omega
#print axioms lowWins
#print axioms temporalSwitch
#print axioms sensitivity
end DecisionCurve
