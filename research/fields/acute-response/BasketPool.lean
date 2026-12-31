import Std
namespace BasketPool

-- Conditional on nesting the inferred review subset inside the registry
-- cohort and keeping a single event definition, how many events lie outside?
def omitted (total kept outside : Nat) : Prop := kept + outside = total

theorem outcome (a b : Nat) (f : omitted 5 4 a) (c : omitted 3 2 b) :
    a = 1 ∧ b = 1 := by unfold omitted at *; omega
theorem safety (a b : Nat) (f : omitted 13 4 a) (c : omitted 11 2 b) :
    a = 9 ∧ b = 9 ∧ a ≤ 41-31 ∧ b ≤ 44-27 := by unfold omitted at *; omega

-- Both nested readings are possible separately. The subset counts alone
-- cannot choose which registry endpoint is being observed.
theorem riskDirection (a b : Nat) :
    (2+b)*41 > (4+a)*44 ↔ 94 + 44*a < 41*b := by omega
end BasketPool
