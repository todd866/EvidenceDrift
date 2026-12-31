import Std
namespace Witnesses
-- Published F3 values rounded to millionths, squared distances to
-- two-sample centroids multiplied by four. Inputs checked in Python.
def total : Int := 2611172041576 - 1619185384625 + 45019830726842 +
  819338101400 - 17997349687065
def equalWeightTimesEight : Int := 2*2611172041576 - 2*1619185384625 +
  45019830726842 + 8*819338101400 - 8*17997349687065

theorem reversal (removed : Int) (h : removed ≤ 21417079273000) :
    0 < total ∧ 0 < total - removed ∧ equalWeightTimesEight < 0 := by
  unfold total equalWeightTimesEight
  omega

theorem sharedBaseline (young old reference : Int) :
    (young - reference) - (old - reference) = young - old := by omega
end Witnesses
