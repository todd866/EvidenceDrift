import Std

namespace Panel

structure Calls where
  a : Bool
  b : Bool
  c : Bool
  d : Bool
  e : Bool

def first (p : Calls) := p.a.toNat + p.b.toNat + p.c.toNat
def total (p : Calls) := first p + p.d.toNat + p.e.toNat
def switches (p : Calls) := ((decide (first p ≥ 2)) != (decide (total p ≥ 3))).toNat
def split (p : Calls) := (total p == 2 || total p == 3).toNat
def disagree (p : Calls) := (p.d != p.e).toNat
def size (p : Calls) (x : Bool) := if x then total p else 5 - total p
def members (n : Nat) (p : Calls) :=
  (size p p.d == n).toNat + (size p p.e == n).toNat

theorem perPanel (p : Calls) :
    2 * switches p + disagree p + members 2 p = 2 * split p + members 1 p := by
  rcases p with ⟨a,b,c,d,e⟩
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> decide

def tally (f : Calls → Nat) (ps : List Calls) := (ps.map f).sum

theorem aggregate (ps : List Calls) :
    2 * tally switches ps + tally disagree ps + tally (members 2) ps =
    2 * tally split ps + tally (members 1) ps := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    have h := perPanel p
    simp only [tally, List.map_cons, List.sum_cons] at ih ⊢
    omega

end Panel
