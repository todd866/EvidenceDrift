import Std
namespace HeardFood

-- Individual absolute reach differences within each direction.
-- No pair can contribute more than two reaches to that direction.
theorem distinctPairs (a b c d e f : Nat)
    (u : 1 ≤ 2*a) (v : 3 ≤ 2*b) (w : 1 ≤ 2*c)
    (x : 1 ≤ 2*d) (y : 1 ≤ 2*e) (z : 4 ≤ 2*f) :
    4 ≤ a+b+c ∧ 4 ≤ d+e+f ∧ 8 ≤ a+b+c+d+e+f := by omega

-- With ranks doubled, negatives totalling at most 3 yield three lower-tail
-- patterns among the 64 possible signs of the six nonzero control differences.
def low (bits : Nat) : Bool :=
  (3*(bits%2) + 3*(bits/2%2) + 8*(bits/4%2) +
   8*(bits/8%2) + 8*(bits/16%2) + 12*(bits/32%2)) ≤ 3

theorem lowerTail : ((List.range 64).filter low).length = 3 := by decide
end HeardFood
