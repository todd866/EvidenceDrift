import Results
open Science

set_option maxRecDepth 12000
set_option maxHeartbeats 4000000

-- Preserve row order, trial, both denominators and both episode totals.
def project (r : Episodes) := (r.source,r.people.n,r.people.m,r.left,r.right)

def separate (r : Episodes) : Episodes :=
  {r with people := ⟨r.left,r.people.n,r.right,r.people.m⟩}

def study : Field (List Episodes) (List (Nat × Nat × Nat × Nat × Nat)) Bool :=
  ⟨fun xs => xs.all Episodes.holds = true, fun xs => xs.map project,
   fun xs => xs.any Episodes.reversed⟩

theorem sameRecord (xs : List Episodes) :
    (xs.map separate).map project = xs.map project := by
  induction xs with
  | nil => rfl
  | cons h t ih => simp only [List.map_cons, ih]; rfl

theorem six : (results.filter Episodes.reversed).length = 6 := by decide +kernel

theorem verdict : study.cannotAnswer (results.map project) := by
  refine ⟨results, results.map separate, hold, ?_, rfl, sameRecord results, ?_⟩
  · change (results.map separate).all Episodes.holds = true
    decide +kernel
  · change results.any Episodes.reversed ≠ (results.map separate).any Episodes.reversed
    decide +kernel

-- Keeping the affected counts and totals makes this descriptive question decidable.
def complete : Field (List Episodes) (List Episodes) Bool :=
  ⟨study.possible, id, study.question⟩

theorem retained : complete.answers results := by
  intro x y _ _ hx hy
  change x = results at hx
  change y = results at hy
  rw [hx, hy]

theorem whichRows : results.filter Episodes.reversed =
    [n01312766o2, n01850030s4, n01850030s35, n01956110o3, n01969201o4, n03809429o2] := by
  decide +kernel
