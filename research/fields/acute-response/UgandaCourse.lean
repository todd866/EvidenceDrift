namespace UgandaCourse

-- Partition the 91 final noncases by first failed condition.
-- At most 15 were baseline noncases and at most 7 acute cases.
-- Of those meeting all three conditions at most 15 missed all meetings.
theorem bounds (joint noBaseline acuteCase attending missed control : Nat)
    (partition : joint + noBaseline + acuteCase = 91)
    (b : noBaseline ≤ 15) (a : acuteCase ≤ 7) (eligible : joint ≤ 88)
    (meet : attending + missed = joint) (m : missed ≤ 15)
    (c : control ≤ 51) :
    69 ≤ joint ∧ joint ≤ 88 ∧ 54 ≤ attending ∧
    69 * attending ≥ 54 * joint ∧
    100 * (joint * 106) > 100 * (control * 88) + 30 * (88 * 106) := by
  omega

end UgandaCourse
