-- Six binary settings in row-major order. To reach any of A,B,C
-- from the south by sides, enter via F,E, then C or D followed by B.
def selected (n bit : Nat) : Bool := n.testBit bit

def bySide (n : Nat) : Bool :=
  selected n 0 && selected n 1 &&
    (selected n 3 || (selected n 2 && selected n 4))

def byLevel (n : Nat) : Bool :=
  selected n 5 || selected n 4 || selected n 3

theorem sixCellCounts :
    ((List.range 64).filter bySide).length = 10 ∧
    ((List.range 64).filter byLevel).length = 56 := by decide
