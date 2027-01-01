import Std

namespace HusCurve

-- Times are tenths of a month, survival in basis points. Only the
-- necessary half-crossing condition is needed, even with censoring.
def Median (s : Nat → Nat) (m : Nat) : Prop :=
  s m ≤ 5000 ∧ ∀ t, t < m → 5000 < s t

def Later (s : Nat → Nat) (floor : Nat) : Prop :=
  ∃ t, floor ≤ t ∧ 5000 < s t

theorem bound {s : Nat → Nat} {m floor : Nat}
    (down : ∀ i j, i ≤ j → s j ≤ s i)
    (med : Median s m) (obs : Later s floor) : floor < m := by
  obtain ⟨t, ht, hs⟩ := obs
  apply Classical.byContradiction
  intro h
  have le := down m t (by omega)
  have hm := med.1
  omega

-- Each window may supply a different witness time for each arm.
theorem pair {a b : Nat → Nat} {x y early late : Nat}
    (da : ∀ i j, i ≤ j → a j ≤ a i) (db : ∀ i j, i ≤ j → b j ≤ b i)
    (ma : Median a x) (mb : Median b y)
    (ea : Later a early) (eb : Later b early)
    (one : Later a late ∨ Later b late) :
    early < min x y ∧ late < max x y := by
  have ax := bound da ma ea
  have by' := bound db mb eb
  rcases one with ha | hb
  · have := bound da ma ha
    omega
  · have := bound db mb hb
    omega

-- Envelope of both printed pairs for each endpoint, allowing either arm order.
theorem osConflict (x y : Nat) (plot : 420 < min x y ∧ 650 < max x y)
    (printed : min x y ≤ 395 ∧ max x y ≤ 490) : False := by omega

theorem pfsConflict (x y : Nat) (plot : 170 < min x y ∧ 350 < max x y)
    (printed : min x y ≤ 160 ∧ max x y ≤ 330) : False := by omega

#print axioms pair
#print axioms osConflict
#print axioms pfsConflict
end HusCurve
