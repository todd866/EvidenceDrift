import Std

namespace FiniteConfusionBound

def reusedGliomaTotal : Nat := 170
def reusedOtherTotal : Nat := 11
def freshGliomaTotal : Nat := 1
def freshOtherTotal : Nat := 59

def reusedTotal : Nat := reusedGliomaTotal + reusedOtherTotal
def freshTotal : Nat := freshGliomaTotal + freshOtherTotal
def tumourPositives : Nat := reusedTotal + freshTotal
def reportedHits : Nat := 237

theorem cohort_counts :
    reusedTotal = 181 ∧ freshTotal = 60 ∧ tumourPositives = 241 :=
  ⟨rfl, rfl, rfl⟩

theorem fresh_other_hits_lower_bound_general
    (reusedHits freshTargetHits freshOtherHits reusedCap freshTargetCap totalHits : Nat)
    (hTotal : reusedHits + freshTargetHits + freshOtherHits = totalHits)
    (hReused : reusedHits ≤ reusedCap)
    (hFreshTarget : freshTargetHits ≤ freshTargetCap) :
    freshOtherHits + reusedCap + freshTargetCap ≥ totalHits := by
  omega

theorem fresh_other_hits_lower_bound
    (reusedHits freshTargetHits freshOtherHits : Nat)
    (hTotal : reusedHits + freshTargetHits + freshOtherHits = 237)
    (hReused : reusedHits ≤ 181)
    (hFreshTarget : freshTargetHits ≤ 1) :
    freshOtherHits ≥ 55 := by
  omega

structure ConfusionPartition where
  reusedHits : Nat
  freshTargetHits : Nat
  freshOtherHits : Nat
  reusedCap : reusedHits ≤ 181
  freshTargetCap : freshTargetHits ≤ 1
  totalHitsEq : reusedHits + freshTargetHits + freshOtherHits = 237

theorem ConfusionPartition.freshOtherHits_ge_55 (p : ConfusionPartition) :
    p.freshOtherHits ≥ 55 := by
  have h1 := p.reusedCap
  have h2 := p.freshTargetCap
  have h3 := p.totalHitsEq
  omega

structure AggregateWitness where
  reusedGliomaHits : Nat
  reusedOtherHits : Nat
  freshGliomaHits : Nat
  freshOtherHits : Nat
  reusedGliomaCap : reusedGliomaHits ≤ 170
  reusedOtherCap : reusedOtherHits ≤ 11
  freshGliomaCap : freshGliomaHits ≤ 1
  freshOtherCap : freshOtherHits ≤ 59
  totalHitsEq :
    reusedGliomaHits + reusedOtherHits + freshGliomaHits + freshOtherHits = 237

def AggregateWitness.reusedHits (w : AggregateWitness) : Nat :=
  w.reusedGliomaHits + w.reusedOtherHits

def AggregateWitness.freshHits (w : AggregateWitness) : Nat :=
  w.freshGliomaHits + w.freshOtherHits

def AggregateWitness.totalHits (w : AggregateWitness) : Nat :=
  w.reusedHits + w.freshHits

theorem AggregateWitness.reusedHits_le (w : AggregateWitness) :
    w.reusedHits ≤ 181 := by
  dsimp [AggregateWitness.reusedHits]
  have h1 := w.reusedGliomaCap
  have h2 := w.reusedOtherCap
  omega

theorem AggregateWitness.freshHits_le (w : AggregateWitness) :
    w.freshHits ≤ 60 := by
  dsimp [AggregateWitness.freshHits]
  have h1 := w.freshGliomaCap
  have h2 := w.freshOtherCap
  omega

theorem AggregateWitness.totalHits_eq (w : AggregateWitness) :
    w.totalHits = 237 := by
  dsimp [AggregateWitness.totalHits, AggregateWitness.reusedHits, AggregateWitness.freshHits]
  have h := w.totalHitsEq
  omega

def AggregateWitness.toPartition (w : AggregateWitness) : ConfusionPartition where
  reusedHits := w.reusedHits
  freshTargetHits := w.freshGliomaHits
  freshOtherHits := w.freshOtherHits
  reusedCap := w.reusedHits_le
  freshTargetCap := w.freshGliomaCap
  totalHitsEq := by
    dsimp [AggregateWitness.reusedHits]
    exact w.totalHitsEq

theorem AggregateWitness.freshOtherHits_ge_55 (w : AggregateWitness) :
    w.freshOtherHits ≥ 55 :=
  w.toPartition.freshOtherHits_ge_55

theorem AggregateWitness.freshOtherHits_bounds (w : AggregateWitness) :
    55 ≤ w.freshOtherHits ∧ w.freshOtherHits ≤ 59 := by
  have hLower := w.freshOtherHits_ge_55
  have hUpper := w.freshOtherCap
  omega

def witnessFreshGliomaMissed : AggregateWitness where
  reusedGliomaHits := 170
  reusedOtherHits := 11
  freshGliomaHits := 0
  freshOtherHits := 56
  reusedGliomaCap := by omega
  reusedOtherCap := by omega
  freshGliomaCap := by omega
  freshOtherCap := by omega
  totalHitsEq := by omega

def witnessFreshGliomaHit : AggregateWitness where
  reusedGliomaHits := 170
  reusedOtherHits := 11
  freshGliomaHits := 1
  freshOtherHits := 55
  reusedGliomaCap := by omega
  reusedOtherCap := by omega
  freshGliomaCap := by omega
  freshOtherCap := by omega
  totalHitsEq := by omega

theorem witnesses_same_reused_hits :
    witnessFreshGliomaMissed.reusedHits = witnessFreshGliomaHit.reusedHits :=
  rfl

theorem witnesses_same_reused_breakdown :
    witnessFreshGliomaMissed.reusedGliomaHits = witnessFreshGliomaHit.reusedGliomaHits ∧
    witnessFreshGliomaMissed.reusedOtherHits = witnessFreshGliomaHit.reusedOtherHits :=
  ⟨rfl, rfl⟩

theorem lower_bound_tight :
    ∃ w : AggregateWitness, w.freshOtherHits = 55 :=
  ⟨witnessFreshGliomaHit, rfl⟩

theorem fresh_glioma_unidentifiable_from_aggregate :
    ∃ wMiss wHit : AggregateWitness,
      wMiss.reusedHits = wHit.reusedHits ∧
      wMiss.totalHits = 237 ∧
      wHit.totalHits = 237 ∧
      wMiss.freshGliomaHits = 0 ∧
      wHit.freshGliomaHits = 1 :=
  ⟨witnessFreshGliomaMissed, witnessFreshGliomaHit, rfl, rfl, rfl, rfl, rfl⟩

end FiniteConfusionBound

#print axioms FiniteConfusionBound.fresh_other_hits_lower_bound
#print axioms FiniteConfusionBound.fresh_glioma_unidentifiable_from_aggregate

-- Conditional on 171 gliomas and 70 other tumours in the positive group.
theorem histology_precision_counts (gliomaHits otherHits controlCalls : Nat)
    (hg : gliomaHits ≤ 171) (ho : otherHits ≤ 70)
    (ht : gliomaHits + otherHits = 237) (hc : controlCalls = 36) :
    167 ≤ gliomaHits ∧ gliomaHits ≤ 171 ∧
      gliomaHits + otherHits + controlCalls = 273 := by
  omega

#print axioms histology_precision_counts
