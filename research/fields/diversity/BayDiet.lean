import Std
namespace BayDiet

-- Fractions in whole percentages. x and y denote non-fish shares of marine protein.
theorem enseada (x y : Int) :
    77 * (100 - x) < 68 * (100 - y) ↔ 900 + 68*y < 77*x := by omega

theorem forte (x y : Int) :
    69 * (100 - x) < 64 * (100 - y) ↔ 500 + 64*y < 69*x := by omega

theorem ten (x : Int) :
    (77 * (100 - x) < 68 * 90 ↔ 21 ≤ x) ∧
    (69 * (100 - x) < 64 * 90 ↔ 17 ≤ x) := by omega
end BayDiet
