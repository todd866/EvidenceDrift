namespace RuleValue

-- For two arms a common prognostic shift preserves the action ordering.
theorem common (p q shift : Int) :
    p + shift ≤ q + shift ↔ p ≤ q := by omega

-- Once both arms' residuals are averaged under random allocation, the
-- nuisance predictions cancel. Integer scores can represent rational
-- probabilities in common units. This is an algebraic identity only.
theorem augmented (p q u v delta : Int) :
    delta * ((v-u) + (q-v) - (p-u)) = delta * (q-p) := by
  congr 1
  omega

-- Squared excess risk for each arm on the same probability scale.
def excess (p q a b : Int) := (a-p)^2 + (b-q)^2

-- True success rates 60 and 55 percent. A closer predictor reverses
-- the treatment ordering. This is a logical witness, not clinical data.
theorem witness :
    excess 60 55 57 58 < excess 60 55 70 50 ∧
    (70 : Int) > 50 ∧ (57 : Int) < 58 ∧ (60 : Int) > 55 := by decide

end RuleValue
