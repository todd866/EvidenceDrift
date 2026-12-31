namespace Resolution

-- A cell contains people who would reach pregnancy under just one
-- strategy. Common successes and common failures cancel in the contrast.
structure Cell where
  naturalOnly : Nat
  programmedOnly : Nat

def contrast (c : Cell) : Int := (c.naturalOnly : Int) - c.programmedOnly

def switches (c : Cell) : Int := (c.naturalOnly : Int) + c.programmedOnly

def magnitude (x : Int) : Int := max x (-x)

-- A sign chosen without seeing the evaluation outcomes cannot increase
-- the population contrast above the fraction of outcomes that differ.
theorem signed (c : Cell) (s : Int) (h : s = -1 ∨ s = 0 ∨ s = 1) :
    s * contrast c ≤ magnitude (contrast c) ∧
    magnitude (contrast c) ≤ switches c := by
  unfold magnitude switches contrast
  rcases h with h|h|h <;> subst s <;> simp <;> omega

-- Splitting true masses, with weights held fixed, cannot weaken the bound.
theorem refinement (x y : Int) :
    magnitude (x+y) ≤ magnitude x + magnitude y := by
  unfold magnitude
  omega

-- Exact increase when two underlying cells favour opposing directions.
theorem cancellation (x y : Int) (hx : 0 ≤ x) (hy : y ≤ 0) :
    magnitude x + magnitude y - magnitude (x+y) = 2 * min x (-y) := by
  unfold magnitude
  omega

end Resolution

namespace Resolution

-- Twice the change in expected pregnancy yield versus always natural.
-- p and q are the two pregnancy event masses in a cell.
theorem policy (p q s : Int) :
    ((1+s)*p + (1-s)*q) - 2*p = s*(p-q) - (p-q) := by
  simp only [Int.add_mul, Int.sub_mul, Int.mul_sub, Int.one_mul]
  omega

end Resolution
