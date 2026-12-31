/- Finite structural scenarios. Boolean success means success by the relevant
   deadline. Edges are hypotheses, not conclusions from the cohort. -/
namespace Bowtie

structure Path where
  change : Bool        -- independently actionable intracranial change
  visible : Bool       -- bedside signs distinguishable from baseline
  observed : Bool      -- serial examination performed in time
  imaged : Bool        -- informative repeat study available in time
  acknowledged : Bool  -- result acted on if available
  handover : Bool      -- concern reaches responsible team
  fallback : Bool      -- later independent escalation succeeds
  responsive : Bool    -- timely rescue would avert the pathway injury
  other : Bool         -- independent route to the same adverse endpoint
  linked : Bool        -- follow-up captures the endpoint
  documented : Bool    -- recognition documented

def bedside (p : Path) := p.visible && p.observed
def radiology (p : Path) := p.imaged && p.acknowledged
def recognised (p : Path) := p.change && (bedside p || radiology p) && p.handover
def missed (p : Path) := p.change && !recognised p
def pathway (p : Path) := missed p && !p.fallback && p.responsive
def adverse (p : Path) := pathway p || p.other
def record (p : Path) :=
  (p.imaged, recognised p && p.documented, adverse p && p.linked)

def helps (edit : Path → Path) (p : Path) := adverse p && !adverse (edit p)
def addScan (p : Path) := {p with imaged := true}
def fixTransfer (p : Path) := {p with handover := true}

theorem missedRoutes (p : Path) :
    missed p = true ↔ p.change = true ∧
      (p.handover = false ∨ (bedside p = false ∧ radiology p = false)) := by
  simp [missed, recognised]
  grind

theorem downstream (p : Path) (h : pathway p = true) : missed p = true := by
  simp [pathway] at h
  exact h.1.1

theorem transferBlocksScan (p : Path) (h : p.handover = false) :
    helps addScan p = false := by
  simp [helps, adverse, pathway, missed, recognised, addScan, h]
  grind

def identifies {S A B : Type} (read : S → A) (target : S → B) :=
  ∀ x y, read x = read y → target x = target y

theorem refinement {S A B C : Type} (read : S → A) (extra : S → C) (target : S → B)
    (h : identifies read target) :
    identifies (fun x => (read x,extra x)) target := by
  intro x y eq
  exact h x y (congrArg Prod.fst eq)

def silent : Path := ⟨true,false,true,false,true,true,false,true,false,false,true⟩
def broken := {silent with handover := false, visible := true}

-- Chart, top event and actual outcome agree, but the effective edits swap.
theorem policyCollision :
    record silent = record broken ∧ missed silent = missed broken ∧
    adverse silent = adverse broken ∧
    helps addScan silent = true ∧ helps addScan broken = false ∧
    helps fixTransfer silent = false ∧ helps fixTransfer broken = true := by decide

-- A fully observed course still leaves the response under an unused edit open.
def refractory := {silent with responsive := false, other := true}
theorem outcomeCollision :
    record silent = record refractory ∧ adverse silent = adverse refractory ∧
    helps addScan silent ≠ helps addScan refractory := by decide

-- A reference assessment plus a timestamped receipt of the concern.
-- This receipt is independent of routine chart documentation in the model.
def audit (p : Path) : List Bool :=
  [p.change, p.observed, p.change && bedside p, radiology p, recognised p,
   missed p && p.fallback, adverse p, p.other]

theorem identifyMiss : identifies (fun p => (p.change,recognised p)) missed := by
  intro x y h
  exact congrArg (fun t : Bool × Bool => t.1 && !t.2) h

def unread := {silent with acknowledged := false}

theorem noScanReadout :
    ¬ identifies (fun p => (record p, audit p)) (helps addScan) := by
  intro h
  have eq := h silent unread (by decide)
  revert eq
  decide

def rival := {silent with other := true}
theorem noPathwayReadout :
    ¬ identifies (fun p => (record p, audit p)) pathway := by
  intro h
  have eq := h rival refractory (by decide)
  revert eq
  decide

def state (i : Nat) : Path :=
  ⟨i.testBit 0,i.testBit 1,i.testBit 2,i.testBit 3,i.testBit 4,i.testBit 5,
   i.testBit 6,i.testBit 7,i.testBit 8,i.testBit 9,i.testBit 10⟩

def row (p : Path) : List Bool :=
  [p.change,p.visible,p.observed,p.imaged,p.acknowledged,p.handover,p.fallback,
   p.responsive,p.other,p.linked,p.documented,(record p).2.1,(record p).2.2,
   missed p,pathway p,adverse p,helps addScan p,helps fixTransfer p] ++ audit p
end Bowtie

def main : IO Unit := do
  IO.println "change visible observed imaged acknowledged handover fallback responsive other linked documented chartRecognition chartOutcome missed pathway adverse scanBenefit transferBenefit reference exam signal review transfer rescue endpoint competing"
  for i in List.range 2048 do
    IO.println (String.intercalate " " ((Bowtie.row (Bowtie.state i)).map fun b => if b then "1" else "0"))
