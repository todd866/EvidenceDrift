import Std

namespace PicWaves

-- The four cells refer to membership in the two later survey waves.
theorem twoWaves (both earlyOnly lateOnly neither : Nat)
    (total : both + earlyOnly + lateOnly + neither = 1356)
    (early : both + earlyOnly = 991) (late : both + lateOnly = 805) :
    440 ≤ both ∧ both ≤ 805 := by omega

-- If both late waves are restricted to the 24-month respondents.
theorem restricted (both earlyOnly lateOnly : Nat)
    (frame : both + earlyOnly + lateOnly ≤ 1159)
    (early : both + earlyOnly = 991) (late : both + lateOnly = 805) :
    637 ≤ both := by omega

-- Among the late overlap, missing baseline and 12-month surveys
-- account for at most the two cohort-wide nonresponse counts.
theorem everyWave (both all droppedBaseline droppedYear : Nat)
    (bound : 440 ≤ both)
    (partition : all + droppedBaseline + droppedYear = both)
    (baseline : droppedBaseline ≤ 1356 - 1187)
    (year : droppedYear ≤ 1356 - 1126) :
    41 ≤ all := by omega

end PicWaves
