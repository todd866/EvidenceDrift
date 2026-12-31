import Std
namespace Remission

-- Each observed PHQ remission is in exactly one BDI category.
-- Even putting all BDI remissions and missing responses there first
-- leaves this many PHQ-positive, BDI-negative people.
theorem required (yes both disagree unknown otherYes otherMissing : Nat)
    (partition : yes = both + disagree + unknown)
    (cap : both ≤ otherYes) (missing : unknown ≤ otherMissing) :
    yes - (otherYes + otherMissing) ≤ disagree := by omega

-- Twelve-week Table 4 under the figure's attendance ceilings.
theorem twelve (drugOverlap drugUnknown drugOnly placeboOverlap placeboUnknown placeboOnly : Nat)
    (d : 190 = drugOverlap + drugOnly + drugUnknown)
    (p : 170 = placeboOverlap + placeboOnly + placeboUnknown)
    (d1 : drugOverlap ≤ 131) (d2 : drugUnknown ≤ 264 - 256)
    (p1 : placeboOverlap ≤ 102) (p2 : placeboUnknown ≤ 265 - 259) :
    113 ≤ drugOnly + placeboOnly := by omega

-- An observable binary category and its marginals permit offsetting
-- flows. Counts per 1000 use the rounded fitted mixture shares.
theorem transitions (both enter leave : Nat)
    (t : both + enter = 245) (c : both + leave = 96) :
    149 ≤ enter ∧ enter ≤ 245 ∧ enter = 149 + leave := by omega

-- Those whose score is between nested cutoffs necessarily have a
-- different answer from their self-rating under exactly one rule.
theorem switchMismatch (better other : Nat) (h : better + other = 151) :
    76 ≤ better ∨ 76 ≤ other := by omega

#print axioms required
#print axioms twelve
#print axioms transitions
#print axioms switchMismatch
end Remission
