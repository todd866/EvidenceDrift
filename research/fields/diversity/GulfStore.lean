import Std

-- Number of phases that have opened at least once in the last L+1 slots.
def eligible (v w L : Nat) :=
  ((List.range 11).filter fun x =>
    (List.range (L+1)).any fun t => decide ((x + v*(11-t))%11 < w)).length

def countSchedules (L : Nat) :=
  eligible 4 2 L * eligible 2 3 L * eligible 3 4 L

theorem windows :
    countSchedules 0 = 24 ∧ countSchedules 2 = 420 ∧
    countSchedules 6 = 1210 ∧ countSchedules 7 = 1331 := by native_decide

-- Under a random bin boundary, min(span,width) of the width positions split the visits.
theorem binPositions (span width : Nat) :
    width - span + min span width = width := by omega

-- Table S2's week-two autumn energies in hundredths of a kcal.
theorem autumnPair : 13536 + 11092 = 2 * 12314 ∧ 13536 > 12314 := by decide
