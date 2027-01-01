namespace NileMask

-- The fold labels are in hundredths. If each is within half a unit,
-- their weighted average is within half a unit of 100.
def fits (n s : Nat) : Prop := 199*n ≤ 2*s ∧ 2*s ≤ 201*n

def pooled (a b c : Nat) :=
  a*(1776*125 + 2156*82 + 2590*82) +
  b*(1890*115 + 1322*64 + 1474*66) + c*(29933*102)

theorem pooled_check :
    ¬fits 41141 (pooled 1 1 1) ∧ fits 105693 (pooled 1 2 3) := by
  unfold fits pooled
  decide

end NileMask
