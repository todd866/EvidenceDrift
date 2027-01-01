import Std

namespace VivreRemit

-- Partition global remitters by recorded symptom status. No nesting assumption.
theorem floor (both failed unknown global symptom missing : Nat)
    (partition : global = both + failed + unknown)
    (overlap : both ≤ symptom) (unseen : unknown ≤ missing) :
    global - (symptom + missing) ≤ failed := by omega

-- Cross multiply risk differences by the same positive arm-size product.
-- v and d denote final successes after arbitrary completion, g global, s symptom.
theorem fas (vg dg vs ds : Nat) (a : 96 ≤ vg) (b : dg ≤ 71 + 7)
    (c : vs ≤ 53 + 14) (d : 58 ≤ ds) :
    293 * vs + 309 * dg + 2317 ≤ 293 * vg + 309 * ds := by omega

theorem treated (vg dg vs ds : Nat) (a : 96 ≤ vg) (b : dg ≤ 71 + 7)
    (c : vs ≤ 53 + 15) (d : 58 ≤ ds) :
    293 * vs + 310 * dg + 2004 ≤ 293 * vg + 310 * ds := by omega

theorem randomized (vg dg vs ds : Nat) (a : 96 ≤ vg) (b : dg ≤ 71 + 7)
    (c : vs ≤ 53 + 17) (d : 58 ≤ ds) :
    293 * vs + 312 * dg + 1378 ≤ 293 * vg + 312 * ds := by omega

end VivreRemit
