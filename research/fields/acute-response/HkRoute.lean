import Std
namespace HkRoute

-- Counts of affirmative histories, with a,b,c in chronological order.
structure History where
  a : Nat
  b : Nat
  c : Nat
  ab : Nat
  ac : Nat
  bc : Nat
  abc : Nat

def fits (p : History) (x y z u : Nat) : Prop :=
  p.a + p.ab + p.ac + p.abc = x ∧
  p.b + p.ab + p.bc + p.abc = y ∧
  p.c + p.ac + p.bc + p.abc = z ∧
  p.a + p.b + p.c + p.ab + p.ac + p.bc + p.abc = u

def repeated (p : History) := p.ab + p.ac + p.bc + p.abc
def lateAndEarlier (p : History) := p.ac + p.bc + p.abc

theorem excess (p : History) (x y z u : Nat) (h : fits p x y z u) :
    x + y + z = u + repeated p + p.abc := by
  unfold fits at h
  unfold repeated
  omega

theorem undetected (p : History) (h : fits p 21 16 34 42) :
    15 ≤ repeated p ∧ repeated p ≤ 29 ∧
    13 ≤ lateAndEarlier p ∧ lateAndEarlier p ≤ 29 := by
  unfold fits at h
  unfold repeated lateAndEarlier
  omega

theorem detected (p : History) (h : fits p 18 27 42 54) :
    17 ≤ repeated p ∧ repeated p ≤ 33 ∧
    15 ≤ lateAndEarlier p ∧ lateAndEarlier p ≤ 33 := by
  unfold fits at h
  unfold repeated lateAndEarlier
  omega
end HkRoute
