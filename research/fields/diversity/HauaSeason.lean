import Std

theorem mismatch : 7+5+2+1 = 15 ∧ 5+2 = 7 ∧ 15+7 = 14+8 := by decide

-- Minimum winter trips for topshells and minimum other trips for limpets.
def trips (n k : Nat) := (n + k - 1) / k
def gapPositive (topWinter topOther limpWinter k : Nat) (other : List Nat) : Bool :=
  decide (trips topWinter k * (other.map (fun n => trips n k)).sum >
    limpWinter * topOther)

def caps (k : Nat) := gapPositive 13 1 22 k [5,2,1,2,4,5,10]
def neo (k : Nat) := gapPositive 14 2 39 k
  [2,1,9,1,3,1,4,3,3,6,3,5,1,3,2,1,1,1]

theorem capsBoundary : caps 6 = true ∧ caps 7 = false := by decide
theorem neoBoundary : neo 4 = true ∧ neo 5 = false := by decide
