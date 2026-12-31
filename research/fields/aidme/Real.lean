import Results
open Science
set_option maxRecDepth 4096

-- Synthetic caseloads in the analysis set. Controls have no remissions.
def active := List.replicate 10 3 ++ List.replicate 6 2
def controlSizes := List.replicate 8 2 ++ List.replicate 3 1
def packed := List.replicate 4 3 ++ List.replicate 12 0
def spread := List.replicate 12 1 ++ List.replicate 4 0
def occupied (x : List Nat) := (x.filter (· > 0)).length

-- Uniformly choose 16 of 27 clinicians. A one-sided tail at the observed
-- maximum requires all k clinicians with any remission to be selected.
def passes (k : Nat) := decide (20 * combinations 16 k < combinations 27 k)
def layout : Field (List Nat) Counts Bool where
  possible x := x.length = active.length ∧
    (x.zip active).all (fun p => decide (p.1 ≤ p.2)) = true
  record x := ⟨x.sum, active.sum, 0, controlSizes.sum⟩
  question x := passes (occupied x)

theorem benchmark : passes 4 = false ∧ passes 12 = true := by decide
theorem verdict : layout.cannotAnswer exitMadrs.cells :=
  ⟨packed, spread, by unfold layout; dsimp; decide, by unfold layout; dsimp; decide,
    by decide, by decide, by decide⟩

-- Fixed final-visit outcomes with the same analysis set under both imputations.
theorem mismatch : 8 + (42 - 32) ≠ (19 : Nat) ∧ 8 + (42 - 36) ≠ (19 : Nat) ∧
    0 + (19 - 18) = (1 : Nat) := by decide
theorem implied (n : Nat) (h : 8 + (42 - n) = 19) : n = 31 := by omega
theorem percentage : rounds 8 42 1000 131 = false ∧ rounds 8 61 1000 131 = true := by decide

-- Of 12 active remitters, 4 matched and 7 did not. Count the unknown either way.
theorem minority (unknownMatch : Nat) (h : unknownMatch ≤ exitMadrs.cells.a - (4+7)) :
    2 * (4 + unknownMatch) < exitMadrs.cells.a := by
  simp [exitMadrs] at h ⊢
  omega
