namespace Capture

-- h missed severe cases among d recorded patients without high alert.
-- Adding all 49 omitted non-severe, non-alert cases changes h/d to h/(d+49).
-- Ratio >= 88/39 after cancelling h > 0 and clearing denominators.
theorem concentration (h d : Nat) (limit : d ≤ 39) :
    88 * (h*d) ≤ 39 * (h*(d+49)) := by
  have small := Nat.mul_le_mul_left h limit
  rw [Nat.mul_add]
  omega

-- If the threshold is missed-severe cases / total severe cases,
-- the omitted records have no effect on either term.
structure Matrix where
  severeAlert : Nat
  otherAlert : Nat
  severeQuiet : Nat
  otherQuiet : Nat

def recover (m : Matrix) (n : Nat) :=
  {m with otherQuiet := m.otherQuiet+n}

def missed (m : Matrix) := (m.severeQuiet,m.severeAlert+m.severeQuiet)
def precision (m : Matrix) := (m.severeAlert,m.severeAlert+m.otherAlert)

theorem stable (m : Matrix) (n : Nat) :
    missed (recover m n) = missed m ∧ precision (recover m n) = precision m :=
  ⟨rfl,rfl⟩

-- Once any missing case could have been severe, the argument no longer applies.
theorem sensitivity (m : Matrix) (someAlert : 0 < m.severeAlert) :
    m.severeQuiet*(m.severeAlert+m.severeQuiet+1) <
    (m.severeQuiet+1)*(m.severeAlert+m.severeQuiet) := by
  rw [Nat.mul_add, Nat.add_mul]
  omega
end Capture
