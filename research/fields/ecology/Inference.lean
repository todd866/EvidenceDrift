import Field
open Science

-- Finds proportional to occupation times recovery. Equal survey effort,
-- equal per-person deposition, and recovery in percent for illustration.
structure Shore where
  people : Nat
  recovery : Nat
  inland : Nat
  inlandRecovery : Nat

def shore : Field Shore (Nat × Nat) Bool where
  possible w := 0 < w.recovery ∧ w.recovery < w.inlandRecovery ∧ w.inlandRecovery ≤ 100
  record w := (w.people*w.recovery, w.inland*w.inlandRecovery)
  question w := decide (w.people > w.inland)

theorem verdict : shore.cannotAnswer (1000,5000) :=
  ⟨⟨200,5,100,50⟩, ⟨50,20,100,50⟩, by simp [shore], by simp [shore], rfl, rfl, by decide⟩

-- With a 1:5 observed ratio, dominance requires a recovery ratio below 1:5.
theorem boundary (c i pc pi : Nat) (h : 5*(c*pc) = i*pi) (hi : 0 < i)
    (hp : 0 < pc) : c > i ↔ 5*pc < pi := by
  have eq : c*(5*pc) = i*pi := by rw [Nat.mul_left_comm, h]
  constructor
  · intro hc
    have a := Nat.mul_lt_mul_of_pos_right hc (Nat.mul_pos (by decide : 0 < 5) hp)
    rw [eq] at a
    exact Nat.lt_of_mul_lt_mul_left a
  · intro hl
    have a := Nat.mul_lt_mul_of_pos_left hl hi
    rw [← eq] at a
    exact Nat.lt_of_mul_lt_mul_right a

-- Identical proportional recruitment after egg removal or other losses.
def recruitment (eggs harvest loss : Nat) := eggs*(100-harvest)*(100-loss)
theorem causalAlternatives : recruitment 100 20 10 = recruitment 100 0 28 := by decide

-- Printed fasting glucose quartiles in tenths of mmol/L.
theorem impossible : ¬ (11 ≤ (58:Nat) ∧ 58 ≤ 54) ∧
    ¬ (19 ≤ (59:Nat) ∧ 59 ≤ 54) := by decide
