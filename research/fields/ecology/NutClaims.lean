-- Conditional on the reconstructed rank pattern, three positive counts
-- are ones and the remaining three are strictly ordered.
theorem twoPairs (a b c : Nat) (hab : a < b) (hbc : b < c)
    (lo : 2 ≤ a) (total : 3 + a + b + c = 18) :
    11 ≤ b + c ∧ b + c ≤ 13 := by omega

-- Count subsets with rank sum at most 2.5 using doubled midranks.
def choices : List Nat → Nat → Nat
  | [], _ => 1
  | w :: ws, n => choices ws n + if w ≤ n then choices ws (n-w) else 0

theorem lowerTail : choices [5,5,5,5,10,12,14] 5 = 5 := by decide
