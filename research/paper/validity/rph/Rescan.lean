/- Partial verification after changing who gets imaged.
   Counts refer to a binary outcome under a common ascertainment protocol. -/
namespace Rescan

structure Screen where
  total : Nat
  tested : Nat
  detected : Nat

def feasible (s : Screen) (h : Nat) :=
  s.detected ≤ s.tested ∧ s.tested ≤ s.total ∧ h ≤ s.total - s.tested

def selected (s : Screen) (h : Nat) :=
  feasible s h ∧ h * s.tested ≤ s.detected * (s.total - s.tested)

def rises (a b : Screen) (x y : Nat) :=
  (a.detected + x) * b.total < (b.detected + y) * a.total

theorem endpoints (a b : Screen) (x y xmax ymax : Nat)
    (hx : x ≤ xmax) (hy : y ≤ ymax) :
    (a.detected + xmax) * b.total ≥ (a.detected + x) * b.total ∧
    (b.detected + y) * a.total ≤ (b.detected + ymax) * a.total :=
  ⟨Nat.mul_le_mul_right _ (Nat.add_le_add_left hx _),
   Nat.mul_le_mul_right _ (Nat.add_le_add_left hy _)⟩

def pre : Screen := ⟨62,56,3⟩
def post : Screen := ⟨83,46,4⟩

theorem caps (x y : Nat) :
    selected pre x ∧ selected post y ↔ x = 0 ∧ y ≤ 3 := by
  simp [selected, feasible, pre, post]
  omega

theorem tipping (x y : Nat) (h : selected pre x ∧ selected post y) :
    rises pre post x y ↔ 1 ≤ y := by
  have h' := (caps x y).mp h
  simp [rises, pre, post]
  omega

theorem indistinguishable :
    selected pre 0 ∧ selected post 0 ∧ selected post 1 ∧
    rises post pre 0 0 ∧ rises pre post 0 1 := by
  simp [selected, feasible, rises, pre, post]

end Rescan
