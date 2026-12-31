/- A two-patient extension. The shared resource is one timely review slot.
   These are stress scenarios. No estimated event frequencies or clinical rules. -/
namespace BowtieQueue

structure Shift where
  indexNeed : Bool       -- index scan and review would avert one loss
  competingNeed : Bool   -- timely review of another patient would avert one loss
  spare : Bool           -- capacity for both before their deadlines
  backup : Bool       -- alternative reviewer actually available for the second

def displaced (s : Shift) := !s.spare && !s.backup
def before (s : Shift) := s.indexNeed.toNat
def after (s : Shift) := (s.competingNeed && displaced s).toNat

theorem noDisplacement (s : Shift) (h : s.spare = true ∨ s.backup = true) :
    after s ≤ before s := by
  rcases h with h | h <;> simp [after, displaced, h]

theorem worsens (s : Shift) :
    before s < after s ↔ s.indexNeed = false ∧ s.competingNeed = true ∧
      s.spare = false ∧ s.backup = false := by
  rcases s with ⟨a,b,c,d⟩
  cases a <;> cases b <;> cases c <;> cases d <;> decide

-- Counts for one service over many such shifts. Each loss has unit weight.
-- For a fixed number of index gains, unknown intersection of displacement
-- and competing need determines whether net losses can exceed gains.
theorem guaranteed (gains displacedCount need overlap : Nat)
    (hd : overlap ≤ displacedCount) (hn : overlap ≤ need)
    (h : displacedCount ≤ gains ∨ need ≤ gains) : overlap ≤ gains := by omega

theorem guaranteedLoss (gains shifts displacedCount need overlap : Nat)
    (cap : displacedCount + need ≤ shifts + overlap)
    (h : shifts + gains < displacedCount + need) : gains < overlap := by omega

-- Same 10 shifts, 2 index rescues, 4 displacements, 4 competing needs.
-- Columns are both, displaced only, need only, neither.
def fitsShift (a b c d : Nat) := (a+b == 4 && a+c == 4 && a+b+c+d == 10)
theorem opposite :
    fitsShift 0 4 4 2 = true ∧ fitsShift 4 0 0 6 = true ∧ 0 < 2 ∧ 2 < 4 := by decide
end BowtieQueue
