import Std
namespace Paired

-- One stratum with h history-positive, u nonusers, and x in both.
def Cells (n h u x : Nat) : Prop :=
  ∃ b c d : Nat, x + b = h ∧ x + c = u ∧ x + b + c + d = n

theorem range_iff (n h u x : Nat) :
    Cells n h u x ↔ x ≤ h ∧ x ≤ u ∧ h + u ≤ n + x := by
  unfold Cells
  constructor
  · rintro ⟨b,c,d,hc⟩
    omega
  · intro he
    exact ⟨h-x,u-x,n+x-(h+u),by omega⟩

-- The first two cells vary independently. The third is determined.
def Fits (a b c : Nat) : Prop :=
  Cells 40 17 21 a ∧ Cells 125 13 30 b ∧ Cells 584 91 118 c ∧ a+b+c = 39

theorem rectangle (a b c : Nat) :
    Fits a b c ↔ a ≤ 17 ∧ b ≤ 13 ∧ c = 39 - (a+b) := by
  simp only [Fits, range_iff]
  omega

-- Both orders are feasible in the largest stratum, with fixed margins.
theorem swap :
    Fits 10 10 19 ∧ Fits 11 10 18 ∧
    19*493 > (118-19)*91 ∧ 18*493 < (118-18)*91 := by
  simp only [rectangle]
  decide
end Paired
