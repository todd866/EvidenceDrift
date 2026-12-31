import Std
namespace MiOrder
inductive Measure where | odds | hazard | risk deriving DecidableEq
inductive Direction where | treatedFirst | untreatedFirst deriving DecidableEq
open Measure Direction
-- Printed panel order, with the effect types and directions of source reports.
def panel : List (Measure × Direction) :=
  [(odds,treatedFirst), (hazard,treatedFirst), (hazard,untreatedFirst),
   (hazard,treatedFirst), (hazard,treatedFirst), (hazard,treatedFirst),
   (risk,treatedFirst)]

theorem asLabelled : (panel.filter (· == (hazard,treatedFirst))).length = 4 := by
  decide

-- For a fixed set of positive relative weights, reversing a positive
-- log estimate decreases the weighted numerator. Re-estimation of the
-- heterogeneity variance is separate and checked numerically.
theorem reversal (rest contribution : Int) (h : 0 < contribution) :
    rest - contribution < rest + contribution := by omega

end MiOrder
