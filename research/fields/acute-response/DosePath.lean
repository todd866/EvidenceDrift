import Std
namespace DosePath

-- Binary potential responses at one horizon, for a common population.
structure Cells where
  both : Nat
  upOnly : Nat
  stayOnly : Nat
  neither : Nat
  deriving DecidableEq

def size (x : Cells) := x.both + x.upOnly + x.stayOnly + x.neither
def up (x : Cells) := x.both + x.upOnly
def stay (x : Cells) := x.both + x.stayOnly

theorem overlap (x : Cells) :
    up x + stay x ≤ size x + x.both ∧ x.both ≤ min (up x) (stay x) := by
  unfold up stay size
  omega

-- Lower endpoints 55.5% and 69.5%. Sharp ratio 50/111.
theorem rounded (x : Cells) (a : 111 * size x ≤ 200 * up x)
    (b : 139 * size x ≤ 200 * stay x) :
    50 * up x ≤ 111 * x.both := by
  unfold size up stay at *
  omega

def total (t r : Cells) : Cells :=
  ⟨t.both+r.both, t.upOnly+r.upOnly, t.stayOnly+r.stayOnly, t.neither+r.neither⟩
def selective (t r : Cells) := up t + stay r

theorem balance (t r : Cells) :
    selective t r + t.stayOnly = stay (total t r) + t.upOnly := by
  unfold selective stay up total
  simp only
  omega

-- t is marked before the decision, r is everyone else.
def witness (t r : Cells) (y : Nat) : Prop :=
  size t = 10 ∧ total t r = ⟨46,10,24,20⟩ ∧
  up (total t r) = 56 ∧ stay (total t r) = 70 ∧ selective t r = y

theorem reversal :
    witness ⟨0,10,0,0⟩ ⟨46,0,24,20⟩ 80 ∧
    witness ⟨0,0,10,0⟩ ⟨46,10,14,20⟩ 60 := by
  unfold witness
  decide
end DosePath
