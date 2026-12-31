import Std
namespace Esteem

-- Common denominator 10^6 * (10^6 - 651^2) for the residual R² terms.
def uniquePart (a b : Int) := (1000*a - 651*b)^2
def joint (a b : Int) := b^2 * (1000000 - 651^2) + uniquePart a b

theorem overlap : 2 * (uniquePart 362 424 + uniquePart 424 362) <
    joint 362 424 := by decide

-- Moving one exposure from a less exposed person to an equally or more
-- exposed one. x and y are their no-hit probabilities after removing the
-- transferred exposure. Risks per trial are p/d. Clear the denominator.
theorem concentrate (x y p : Nat) (h : x ≤ y) : p*x ≤ p*y :=
  Nat.mul_le_mul_left p h

theorem fewerPeople : 2 * (10^5 - 9^5) < 10^5 := by decide
end Esteem
