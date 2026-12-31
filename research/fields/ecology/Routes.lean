import Std
namespace Routes
-- In thousandths. Okavango is closest, but exceeds the acceptance radius squared.
theorem outside : 11340 < 98691 ∧ 98691 < 217527 := by decide
-- Allow switches in either direction between the two reported candidates.
-- At Corner Cave, five of six Boteti and three of seven Ngami have alternatives.
theorem corner (toLake toRiver : Nat) (a : toLake ≤ 5) (b : toRiver ≤ 3) :
    1 ≤ 6-toLake+toRiver ∧ 4 ≤ 7-toRiver+toLake ∧
    (6-toLake+toRiver)+(7-toRiver+toLake)=13 := by omega
end Routes
