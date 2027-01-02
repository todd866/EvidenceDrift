import Std

namespace BroadLabelIdentity

/-- Prediction counts of a binary classifier stratified by ground-truth class:
    cancer (`C`), benign (`B`), and other control (`H`). -/
structure ClassifierCounts where
  cancerPos  : Nat
  cancerNeg  : Nat
  benignPos  : Nat
  benignNeg  : Nat
  otherControlPos : Nat
  otherControlNeg : Nat

namespace ClassifierCounts

def totalBenign (c : ClassifierCounts) : Nat :=
  c.benignPos + c.benignNeg

/-- Hits under the narrow ("old") positive label `{C}`:
    true cancer calls + benign negatives + otherControl negatives. -/
def oldHits (c : ClassifierCounts) : Nat :=
  c.cancerPos + c.benignNeg + c.otherControlNeg

/-- Hits under the broadened positive label `{C, B}` for the same classifier:
    true cancer calls + benign positives + otherControl negatives. -/
def broadHits (c : ClassifierCounts) : Nat :=
  c.cancerPos + c.benignPos + c.otherControlNeg

/-- Identity over `Nat` counts:
    `broadHits + totalBenign = oldHits + 2 * benignPos`. -/
theorem broadHits_add_totalBenign (c : ClassifierCounts) :
    c.broadHits + c.totalBenign = c.oldHits + 2 * c.benignPos := by
  simp only [broadHits, totalBenign, oldHits]
  omega

end ClassifierCounts

/-- Total signed hit gain moving from model `m1` on the old label to model `m2` on the broad label. -/
def totalHitsGain (m1 m2 : ClassifierCounts) : Int :=
  (m2.broadHits : Int) - (m1.oldHits : Int)

/-- Signed hit gain from broadening the label alone (keeping model `m1` fixed). -/
def broadeningAloneGain (m1 : ClassifierCounts) : Int :=
  (m1.broadHits : Int) - (m1.oldHits : Int)

/-- Broad-label accounting identity from shared hits (`keptHits`), `improved` predictions
    (wrong in `m1`, right in `m2` under the broad label), and `worsened` predictions
    (right in `m1`, wrong in `m2` under the broad label). -/
theorem broadHits_transition_of_kept
    (m1 m2 : ClassifierCounts) (keptHits improved worsened : Nat)
    (hm1 : m1.broadHits = keptHits + worsened)
    (hm2 : m2.broadHits = keptHits + improved) :
    m2.broadHits + worsened = m1.broadHits + improved := by
  omega

/-- Subtraction-free `Nat` two-sided bounds showing `m2.broadHits` differs from `m1.broadHits`
    (equivalently, from `m1.oldHits + 2 * m1.benignPos - m1.totalBenign`) by at most
    `changed = improved + worsened`. -/
theorem two_model_broadHits_nat_bounds
    (m1 m2 : ClassifierCounts) (improved worsened changed : Nat)
    (hChanged : changed = improved + worsened)
    (hTrans : m2.broadHits + worsened = m1.broadHits + improved) :
    (m2.broadHits ≤ m1.broadHits + changed ∧ m1.broadHits ≤ m2.broadHits + changed) ∧
    (m2.broadHits + m1.totalBenign ≤ m1.oldHits + 2 * m1.benignPos + changed ∧
     m1.oldHits + 2 * m1.benignPos ≤ m2.broadHits + m1.totalBenign + changed) := by
  have hBroad := m1.broadHits_add_totalBenign
  refine ⟨⟨by omega, by omega⟩, ⟨by omega, by omega⟩⟩

/-- Two-sided signed-gain bound: total hits gain (`m1` old → `m2` broad) differs from
    broadening the label alone (`m1` old → `m1` broad) by at most `changed = improved + worsened`. -/
theorem totalHitsGain_sub_broadeningAlone_bounds
    (m1 m2 : ClassifierCounts) (improved worsened changed : Nat)
    (hChanged : changed = improved + worsened)
    (hTrans : m2.broadHits + worsened = m1.broadHits + improved) :
    -(changed : Int) ≤ totalHitsGain m1 m2 - broadeningAloneGain m1 ∧
    totalHitsGain m1 m2 - broadeningAloneGain m1 ≤ (changed : Int) := by
  simp only [totalHitsGain, broadeningAloneGain]
  constructor <;> omega

/-- Absolute-value (`Int.natAbs`) form of the gain-difference bound. -/
theorem totalHitsGain_sub_broadeningAlone_natAbs_le
    (m1 m2 : ClassifierCounts) (improved worsened changed : Nat)
    (hChanged : changed = improved + worsened)
    (hTrans : m2.broadHits + worsened = m1.broadHits + improved) :
    (totalHitsGain m1 m2 - broadeningAloneGain m1).natAbs ≤ changed := by
  simp only [totalHitsGain, broadeningAloneGain]
  omega

end BroadLabelIdentity

open BroadLabelIdentity
def prostate : ClassifierCounts := ⟨1309,0,241,0,1,40⟩
def gastric : ClassifierCounts := ⟨1517,0,487,0,1,929⟩
def breast : ClassifierCounts := ⟨1200,79,54,0,14,2669⟩

theorem fixed_calls :
    prostate.oldHits = 1349 ∧ prostate.broadHits = 1590 ∧
    gastric.oldHits = 2446 ∧ gastric.broadHits = 2933 ∧
    breast.oldHits = 3869 ∧ breast.broadHits = 3923 := by decide

#print axioms fixed_calls
#print axioms BroadLabelIdentity.ClassifierCounts.broadHits_add_totalBenign
#print axioms BroadLabelIdentity.totalHitsGain_sub_broadeningAlone_natAbs_le
