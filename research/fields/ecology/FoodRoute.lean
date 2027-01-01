import Std
namespace FoodRoute

theorem changes_and_net (away toward farAway farToward : Int) :
    (away + toward) - (farAway + farToward) =
    ((away - toward) - (farAway - farToward)) + 2 * (toward - farToward) := by
  omega

theorem sensitivity (far : Int) (lo : 16 ≤ far) (hi : far ≤ 17) :
    51 ≤ 68 - far ∧ 68 - far ≤ 52 ∧
    5 ≤ 22 - far ∧ 22 - far ≤ 6 ∧ (22 - 7) - far < 0 := by omega
end FoodRoute
