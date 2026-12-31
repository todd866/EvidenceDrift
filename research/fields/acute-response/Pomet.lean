import Std
namespace Pomet

-- Costs and ICER magnitudes doubled, QALY losses in units of 1/20000.
-- No rounded S6 cost / loss pair yields its printed ratio.
theorem s6 :
    (2*110162+1)*351 < (2*2038-1)*20000 ∧
    (2*74857-1)*355 > (2*1310+1)*20000 := by decide

-- Societal base case. Even rounding in the least favourable direction
-- preserves positive monetary benefit at 20k and negative at 30k.
theorem perspective (saving loss : Int)
    (s : 915 ≤ saving ∧ saving ≤ 917) (q : 349 ≤ loss ∧ loss ≤ 351) :
    0 < saving - 2*loss ∧ saving - 3*loss < 0 := by omega
end Pomet
