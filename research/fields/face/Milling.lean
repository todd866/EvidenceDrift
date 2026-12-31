import Std
namespace Milling
-- p is the integer percent of calories from meat in the second meal.
-- Rates are in tenths, multiplied by 400 for both comparisons.
theorem crossed (p : Nat) (h : p ≤ 100) :
    (4*((100-p)*209+p*129) < 100*(3*202+96) ∧
     4*((100-p)*9165+p*6220) > 100*(3*8130+3361)) ↔
    42 ≤ p ∧ p ≤ 75 := by
  omega

-- Replacing the second meat value can remove the impulse difference.
theorem halfMeal (m : Nat) :
    2*(9165+m) > 3*8130+3361 ↔ 4711 ≤ m := by omega
end Milling
