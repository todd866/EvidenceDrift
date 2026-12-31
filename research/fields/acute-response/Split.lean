import Std

-- Two study tables collapse to identical pooled counts even if the
-- direction in each study changes. These are aggregate arithmetic witnesses.
def favours (n m a b : Nat) : Prop := a*m > b*n
instance (n m a b : Nat) : Decidable (favours n m a b) := by unfold favours; infer_instance

example : 104+101=205 ∧ 105+102=207 ∧ 61+71=132 ∧ 70+57=127 := by decide
example : ¬ favours 104 105 61 70 ∧ favours 101 102 71 57 := by decide
example : 67+65=132 ∧ 64+63=127 ∧ favours 104 105 67 64 ∧ favours 101 102 65 63 := by decide

-- The two denominators assigned to the same arm cannot both hold.
example : ¬ ∃ n : Nat, n = 124 ∧ n = 126 := by omega
