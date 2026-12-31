import Std
namespace Cobern
-- Wins are doubled so a tie contributes one.
theorem strata :
    15*14*8 = 1680 ∧ 7*6*2 = 84 ∧ 8*7*6 = 336 ∧
    1680 - 84 - 336 = 1260 := by decide

theorem pooled_change :
    (2218 : Int) - 1925 =
      (88 - 110) + (426 - 309) + ((2218 - 88 - 426) - (1925 - 110 - 309)) := by decide

end Cobern
