import Std

namespace MindCare
-- Deaths in the cells not fixed directly by the report. Intervention arm
-- also has 3+5 deaths among nested drug recipients and 2 on placebo only.
structure Completion where
  openDrug : Nat
  otherCare : Nat
  none : Nat
  missing : Nat
  usualDrug : Nat
  usualOther : Nat
  usualNone : Nat
  usualMissing : Nat

def Fits (c : Completion) : Prop :=
  c.openDrug ≤ 17 ∧ c.otherCare ≤ 40 ∧ c.none ≤ 45 ∧ c.missing ≤ 15 ∧
  c.usualDrug ≤ 8 ∧ c.usualOther ≤ 12 ∧ c.usualNone ≤ 98 ∧ c.usualMissing ≤ 4 ∧
  8 + c.openDrug + c.otherCare + c.usualDrug + c.usualOther = 14 ∧
  c.none + c.usualNone = 26 ∧ c.missing + c.usualMissing = 4 ∧
  8 + 2 + c.openDrug + c.otherCare + c.none + c.missing = 26 ∧
  c.usualDrug + c.usualOther + c.usualNone + c.usualMissing = 20

def drugDeaths (c : Completion) := 8 + c.openDrug + c.usualDrug

theorem sharp (d : Nat) :
    (∃ c, Fits c ∧ drugDeaths c = d) ↔ 8 ≤ d ∧ d ≤ 14 := by
  constructor
  · rintro ⟨c,h,rfl⟩
    unfold Fits at h
    unfold drugDeaths
    omega
  · intro h
    refine ⟨⟨d-8,14-d,8,2,0,0,18,2⟩, ?_, ?_⟩
    · unfold Fits
      dsimp
      omega
    · unfold drugDeaths
      dsimp
      omega

-- Risk difference denominator 95 * 216. Sign changes between 12 and 13.
theorem sign (c : Completion) (h : Fits c) :
    drugDeaths c * 216 < (42 - drugDeaths c) * 95 ↔ drugDeaths c ≤ 12 := by
  have := (sharp (drugDeaths c)).mp ⟨c,h,rfl⟩
  omega
end MindCare
