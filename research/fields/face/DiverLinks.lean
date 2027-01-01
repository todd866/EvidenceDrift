-- Common scale d for probabilities. r encodes the same-origin rule.
-- X = d*a+r*b and Y = r*a+d*b are the scaled association contrasts.
theorem recoverOwn (a b d r : Nat) :
    d*(d*a+r*b) + r*r*a = r*(r*a+d*b) + d*d*a := by
  grind

theorem recoverSpouse (a b d r : Nat) :
    d*(r*a+d*b) + r*r*b = r*(d*a+r*b) + d*d*b := by
  grind

theorem indistinguishable (d a b : Nat) :
    d*a+d*b = d*(a+b) ∧ d*a+d*b = d*b+d*a := by
  grind
