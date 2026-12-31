import Std
namespace Woodland

-- Multiplicative binomial recurrence. Nat subtraction saturates for k > n.
def choose (n : Nat) : Nat → Nat
 | 0 => 1
 | k+1 => choose n k * (n-k) / (k+1)

-- h objects from the two hunting forms, 12-h from the other two.
-- Remove single-form selections on each side.
def mixed (h : Nat) :=
 (choose 14 h - choose 8 h - choose 6 h) *
 (choose 35 (12-h) - choose 24 (12-h) - choose 11 (12-h))

theorem equalDraw :
    mixed 7 + mixed 8 + mixed 9 + mixed 10 = 1097704168 ∧
    choose 49 12 = 92263734836 := by decide +kernel

-- A lower bound requiring only marginal weights and a shared pool.
theorem joint (both huntOnly allOnly neither : Nat)
    (hunt : 1000*(both+huntOnly) ≥ 658*(both+huntOnly+allOnly+neither))
    (all : 1000*(both+allOnly) ≥ 868*(both+huntOnly+allOnly+neither)) :
    1000*both ≥ 526*(both+huntOnly+allOnly+neither) := by omega
end Woodland
