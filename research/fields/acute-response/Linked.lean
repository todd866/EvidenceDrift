import Std

namespace Linked

-- Each pair counts functional responders and nonresponders.
abbrev Row := Nat × Nat

def loss (r : Row) (predictResponse : Bool) :=
  if predictResponse then r.2 else r.1

def floorErrors (rs : List Row) := (rs.map (fun r => min r.1 r.2)).sum

-- An arbitrary rule may use the row index, even when two rows have equal counts.
def errors (policy : Nat → Bool) : List Row → Nat
  | [] => 0
  | r :: rs => loss r (policy 0) + errors (fun i => policy (i+1)) rs

theorem bound (rs : List Row) (policy : Nat → Bool) :
    floorErrors rs ≤ errors policy rs := by
  induction rs generalizing policy with
  | nil => exact Nat.le_refl 0
  | cons r rs ih =>
    have h : min r.1 r.2 ≤ loss r (policy 0) := by
      unfold loss
      split <;> omega
    exact Nat.add_le_add h (ih (fun i => policy (i+1)))

def s4 : List Row :=
  [(187,63),(190,231),(67,478),(186,33),(557,110),(248,262),(59,243)]

theorem optimum :
    (∀ rule, 770 ≤ errors rule s4) ∧
    errors (fun i => decide (i = 0 ∨ i = 3 ∨ i = 4)) s4 = 770 := by
  constructor
  · intro rule
    exact bound s4 rule
  · decide

end Linked
