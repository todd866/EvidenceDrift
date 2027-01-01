import Std

namespace TwoWaves

-- Improvements from a common baseline of 17, at weeks 3 and 6.
abbrev Block := List (Nat × Nat)
def before : Block := [(6,11),(10,5),(4,2),(8,8)]
def after  : Block := [(10,11),(6,5),(8,2),(4,8)]

def marginal (x : Block) (f g : Nat → Nat) : Nat :=
  (x.map fun (u,v) => f u + g v).sum

def cross (x : Block) : Nat := (x.map fun (u,v) => u*v).sum

def both (x : Block) : Nat :=
  (x.map fun (u,v) => if 17 ≤ 2*u ∧ 17 ≤ 2*v then 1 else 0).sum

def summary (x : Block) :=
  (marginal x, cross x)

theorem same : summary before = summary after := by
  have h : marginal before = marginal after := by
    funext f g
    simp [marginal, before, after]
    <;> omega
  exact Prod.ext h (by decide : cross before = cross after)

theorem distinct : both before = 0 ∧ both after = 1 := by decide

-- Hold 17 other two-visit successes and the comparator fixed.
def ahead (x : Block) : Bool := decide (9*107 < (17 + both x)*56)

theorem impossible
    (f : (((Nat → Nat) → (Nat → Nat) → Nat) × Nat) → Bool)
    (h : ∀ x : Block, f (summary x) = ahead x) : False := by
  have eq := congrArg f same
  rw [h, h] at eq
  exact (by decide : ahead before ≠ ahead after) eq

#print axioms impossible
end TwoWaves
