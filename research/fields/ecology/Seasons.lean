import Std

-- Autumn in earlier vs later, winter in later vs earlier.
-- x and y are the autumn and winter counts among two transferred shells.
theorem transfer_bounds (x y : Nat) (budget : x + y ≤ 2) :
    121 ≤ 20 * (8+x) - 13 * (3-x) ∧
    20 * (8+x) - 13 * (3-x) ≤ 187 ∧
    51 ≤ 13 * (9-y) - 20 * y ∧
    13 * (9-y) - 20 * y ≤ 117 := by
  omega

-- One pooled harvest vector has both a one-year and a four-year explanation.
def harvest (s u a w : Nat) : List Nat := [s,u,a,w]
def pool (years : List (List Nat)) : List Nat :=
  years.foldr (List.zipWith Nat.add) [0,0,0,0]
def together := [harvest 1 3 1 1, harvest 0 0 0 0, harvest 0 0 0 0, harvest 0 0 0 0]
def apart := [harvest 1 0 0 0, harvest 0 3 0 0, harvest 0 0 1 0, harvest 0 0 0 1]
theorem pooled_ambiguity :
    pool together = pool apart ∧
    together.any (fun year => year.all (· > 0)) = true ∧
    apart.any (fun year => year.all (· > 0)) = false := by decide
