namespace Handover

-- A documented, recalled fact can be misinterpreted. A correct response
-- can be initiated even when the clinician cannot recall it later.
structure Episode where
  sent : Bool
  received : Bool
  interpreted : Bool
  able : Bool
  retained : Bool
  interviewed : Bool

def understood (e : Episode) := e.sent && e.received && e.interpreted
def acted (e : Episode) := understood e && e.able
def report (e : Episode) :=
  (e.sent,e.received,if e.interviewed then some (e.received && e.retained) else none)

def clear : Episode := ⟨true,true,true,true,true,true⟩

theorem sameRecall :
    report clear = report {clear with interpreted := false} ∧
    acted clear ≠ acted {clear with interpreted := false} := by decide

theorem sameUnderstanding :
    understood clear = understood {clear with able := false} ∧
    acted clear ≠ acted {clear with able := false} := by decide

theorem forgotten :
    acted {clear with retained := false} = true ∧
    (report {clear with retained := false}).2.2 = some false := by decide

-- S2 nurse recall sensitivity. 530 points across 81 interviews and
-- 452 across 58 are conditional reconstructions, not observed denominators.
theorem commonFill (m : Nat) :
    105 * (452 + 50*m) > 108 * (530 + 24*m) ↔ 4 ≤ m := by omega

-- Units of 1/1000. Include both rounding boundaries conservatively.
theorem questionBound (b f : Nat) (blo : 3095 ≤ b) (bhi : b ≤ 3105)
    (flo : 2365 ≤ f) (fhi : f ≤ 2375) :
    76*b < 100*f ∧ 100*f < 77*b := by omega

end Handover
