import Std
namespace Teachers

-- In units of 1/483, at a common hypothetical take-up k/n
-- among the "they decide" answers, the difference is at least 142/483.
theorem common (k n : Nat) (h : k ≤ n) :
    23*(n + 12*k) + 142*n ≤ 21*(12*n + 9*k) := by omega

-- Even disallowing the two explicit factory exclusions, a tie or
-- reversal requires every other unassigned mill case and no fishing case.
theorem extreme (x y : Nat) (hy : y ≤ 10)
    (rev : 21*(12+x) ≤ 23*(1+y)) : x = 0 ∧ y = 10 := by omega

-- One-to-one family lines. Growth factors f/d and m/d for the two trades.
-- Denominators cancel when comparing forward retention.
theorem forward (f m : Nat) :
    14*f*27 > 5*m*30 ↔ 63*f > 25*m := by omega
end Teachers
