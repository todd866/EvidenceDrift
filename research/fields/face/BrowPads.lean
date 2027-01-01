namespace BrowPads

-- Unit load and travel in 114ths. Second spring gap = 57/114.
-- First pair of compliances (9/10,1), second (1,1/2).
def equilibrium (a b c d x y t : Nat) : Prop :=
  x+y=114 ∧ x>0 ∧ y>0 ∧ b*t=a*x ∧ d*t=d*57+c*y

-- Mean travel multiplied by 2*114^2.
def area (t y : Nat) := 114*t + 57*y

theorem reversed :
    equilibrium 9 10 1 1 90 24 81 ∧ equilibrium 1 1 1 2 76 38 76 ∧
    81>76 ∧ area 81 24 < area 76 38 := by
  unfold equilibrium area
  decide

end BrowPads
