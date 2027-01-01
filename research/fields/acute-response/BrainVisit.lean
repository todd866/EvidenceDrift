import Std
namespace BrainVisit

-- An endpoint at the planned scan. Missing status and death remain separate.
structure PathCounts where
  deaths : Nat
  missing : Nat
  positive : Nat
  negative : Nat

def allocated (p : PathCounts) := p.deaths + p.missing + p.positive + p.negative
def scanned (p : PathCounts) := p.positive + p.negative

def treated : PathCounts := ⟨9, 2, 11, 3⟩
def control : PathCounts := ⟨7, 3, 9, 6⟩

theorem flow : allocated treated = 25 ∧ allocated control = 25 ∧
    scanned treated = 14 ∧ scanned control = 15 := by decide

-- Inputs x and y count extra alive responders among unassessed patients.
def delta (x y : Nat) : Int :=
  4 * ((treated.positive : Int) + x - control.positive - y)

theorem identifiedSet (d : Int) :
    (∃ x y : Nat, x ≤ treated.missing ∧ y ≤ control.missing ∧ d = delta x y) ↔
    -4 ≤ d ∧ d ≤ 16 ∧ 4 ∣ d := by
  simp only [delta, treated, control]
  constructor
  · rintro ⟨x,y,hx,hy,rfl⟩
    omega
  · intro h
    by_cases hd : d ≤ 8
    · exact ⟨0, (2 - d / 4).toNat, by omega, by omega, by omega⟩
    · exact ⟨(d / 4 - 2).toNat, 0, by omega, by omega, by omega⟩

-- The complete-case contrast exceeds even the largest full-arm contrast.
theorem differentQuestion : 100 * (11 * 15 - 9 * 14) > 16 * (14 * 15) := by decide
#print axioms identifiedSet
#print axioms differentQuestion
end BrainVisit
