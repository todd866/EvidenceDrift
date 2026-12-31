/- Conditional counting results. Calls refer to classifications on a fixed set
   of patients. Outcomes after actually changing a policy are not observed. -/
namespace TraumaPolicy

-- A stratum has four cells. beforeOnly and ruleOnly count reclassifications.
structure Pair where
  both : Nat
  beforeOnly : Nat
  ruleOnly : Nat
  neither : Nat

def Pair.fits (x : Pair) (n before rule : Nat) : Prop :=
  x.both + x.beforeOnly + x.ruleOnly + x.neither = n ∧
  x.both + x.beforeOnly = before ∧ x.both + x.ruleOnly = rule

theorem switches (x : Pair) (n a b : Nat) (h : x.fits n a b) :
    x.beforeOnly + b = x.ruleOnly + a ∧
    x.beforeOnly + x.ruleOnly + 2 * x.both = a + b := by
  unfold Pair.fits at h
  omega

-- PMC10971025, Tables 5 and 7. ICU and non-ICU within the reference
-- composite, followed by everyone outside it. These sets are disjoint.
theorem switchFloor (icu other rest : Pair)
    (i : icu.fits 460 384 316)
    (o : other.fits (764-460) (490-384) (437-316))
    (r : rest.fits (3754-764) (974-490) (983-437)) :
    145 ≤ icu.beforeOnly + icu.ruleOnly + other.beforeOnly + other.ruleOnly
      + rest.beforeOnly + rest.ruleOnly := by
  unfold Pair.fits at *
  omega

-- S = ISS ≥16, C = retrospective composite. Partition into S, C minus S
-- and the remainder. Within S, ICU calls fall by 25 but total calls fall
-- by only 20. In C, all low-BP replay gains must be outside S because S
-- has zero observed noncalls with low BP. The rest stratum specifies
-- the call counts outside the union by inclusion-exclusion.
theorem jointFloor (s cOnly rest icu bp : Pair)
    (hS : s.fits 261 221 201)
    (hC : cOnly.fits (764-244) (490-212) (437-191))
    (hR : rest.fits (3754-261-(764-244)) (974-221-(490-212)) (983-201-(437-191)))
    (hI : icu.fits 201 184 159) (hB : bp.fits 74 51 70)
    (icuSub : icu.beforeOnly ≤ s.beforeOnly)
    (bpSub : bp.ruleOnly ≤ cOnly.ruleOnly) :
    85 ≤ s.ruleOnly + cOnly.ruleOnly + rest.ruleOnly ∧
    161 ≤ s.beforeOnly + s.ruleOnly + cOnly.beforeOnly + cOnly.ruleOnly
      + rest.beforeOnly + rest.ruleOnly := by
  unfold Pair.fits at *
  omega

-- Extra premise: all high-risk cases qualify in the rule replay.
theorem highRiskFloor (c rest : Pair) (h : c.fits 764 490 437)
    (r : rest.fits (3754-764) (974-490) (983-437))
    (called : 309 ≤ c.both) (uncalled : 48 ≤ c.ruleOnly) :
    101 ≤ c.beforeOnly ∧ c.beforeOnly ≤ 181 ∧
    211 ≤ c.beforeOnly + c.ruleOnly + rest.beforeOnly + rest.ruleOnly := by
  unfold Pair.fits at *
  omega

theorem surgery (s : Pair) (h : s.fits 140 122 110) :
    s.beforeOnly = 12 + s.ruleOnly ∧ s.beforeOnly ≤ 30 := by
  unfold Pair.fits at h
  omega

-- PMID 42726697. On the common subset of intervention recipients,
-- everyone omitted was either called or uncalled in observed care.
theorem falls (s : Pair) (excludedCalled excludedUncalled : Nat)
    (calls : s.both + s.beforeOnly + excludedCalled = 2154-1598)
    (nocalls : s.ruleOnly + s.neither + excludedUncalled = 919)
    (replay : s.fits ((811-317)+934) (s.both+s.beforeOnly) (811-317)) :
    excludedCalled + excludedUncalled = 47 ∧
    s.ruleOnly + 15 ≤ s.beforeOnly ∧ s.beforeOnly ≤ s.ruleOnly + 62 := by
  unfold Pair.fits at replay
  omega

-- Two possible pairings on the SAME subset, with the same margins.
theorem alternativePairs :
    (Pair.mk 484 25 10 909).fits 1428 509 494 ∧
    (Pair.mk 459 50 35 884).fits 1428 509 494 := by
  unfold Pair.fits
  decide

-- PMC3412315, Table 6. Counting a reduced response as a call
-- reverses the ordering of the two periods on the missed share.
theorem tierReversal :
    35 * 585 < 166 * 183 ∧ 166 * 183 < (35 + 40) * 585 := by
  decide

-- Perth 2013–16. If the age summary covers all 400, a median of 72
-- puts at least half at or above 65. Overlaps refer to separate pairs.
theorem outsideCentre (olderOnly headOnly shared neither : Nat)
    (n : olderOnly + headOnly + shared + neither = 400)
    (median : 200 ≤ olderOnly + shared)
    (head : headOnly + shared = 298) : 98 ≤ shared := by
  omega

theorem headDeaths (dOnly hOnly shared neither : Nat)
    (n : dOnly + hOnly + shared + neither = 400)
    (d : dOnly + shared = 134)
    (h : hOnly + shared = 298) : 32 ≤ shared := by
  omega

-- Selected isolated numeric triggers only. A replay of the destination
-- predicate does not determine even the hospital BP trigger, or vice versa.
def destinationBP (bp : Nat) : Bool := decide (bp ≤ 120)
def fullTeamBP (bp : Nat) : Bool := decide (bp < 90)

theorem destinationDoesNotDetermineTeam :
    ¬ ∃ f : Bool → Bool, ∀ bp, f (destinationBP bp) = fullTeamBP bp := by
  rintro ⟨f, h⟩
  have a := h 85
  have b := h 110
  simp [destinationBP, fullTeamBP] at a b
  simp [a] at b

theorem teamDoesNotDetermineDestination :
    ¬ ∃ f : Bool → Bool, ∀ bp, f (fullTeamBP bp) = destinationBP bp := by
  rintro ⟨f, h⟩
  have a := h 110
  have b := h 125
  simp [destinationBP, fullTeamBP] at a b
  simp [a] at b

end TraumaPolicy
