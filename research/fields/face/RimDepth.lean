import Std
namespace RimDepth

-- Depth is measured behind the eye, in fixed point units.
-- Moving the eye forward offsets the same amount of bony projection.
theorem relative (d bone eye t : Int) :
    (d - bone + eye < t ∧ t < d) ↔
    (0 < d - t ∧ d - t < bone - eye) := by omega

theorem noGain (d bone eye t : Int) (follows : bone ≤ eye) :
    ¬ (d - bone + eye < t ∧ t < d) := by omega

-- Uniformly weighting the six tested paths, the fictional mean
-- anatomy overcounts whenever all assignments satisfy this bound.
theorem excess (switches : Nat) (cap : switches ≤ 31) :
    switches + 14 ≤ 15 * 3 := by omega
end RimDepth
