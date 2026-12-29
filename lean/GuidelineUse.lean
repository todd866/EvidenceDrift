namespace GuidelineUse

-- A printed percentage p in tenths of a percentage point is compatible
-- with an events/total ratio under nearest rounding, allowing either tie.
def compatible (events total p : Nat) : Prop :=
  0 < total ∧ events ≤ total ∧ 2000 * events ≤ (2 * p + 1) * total ∧
    2 * p * total ≤ 2000 * events + total

theorem pooledDirection :
    compatible 110 6510 17 ∧ compatible 38 6489 6 ∧
    ¬ compatible 38 6489 60 ∧
    38 * 6510 < 110 * 6489 ∧ 17 < 60 := by unfold compatible; decide

-- Even if the printed 6% was rounded to whole percents, treating it
-- literally puts every compatible placebo count above the active rate.
theorem wholePercentReversal (events : Nat)
    (lo : 11 * 6489 ≤ 200 * events)
    (hi : 200 * events ≤ 13 * 6489) :
    357 ≤ events ∧ events ≤ 421 ∧ 110 * 6489 < events * 6510 := by
  omega

-- An interval boundary and the point estimate cannot be exchanged.
-- A hazard ratio reported as 0.87, even allowing half a unit in the
-- second decimal place, cannot be a 24% reduction.
theorem hazardRounding (hr : Nat) (l : 865 ≤ hr) (h : hr ≤ 875) :
    125 ≤ 1000 - hr ∧ 1000 - hr ≤ 135 ∧ 1000 - hr ≠ 240 := by omega

end GuidelineUse

namespace GuidelineUse

-- Counts of participants with a first event under both definitions,
-- only on forms, only in the reconstruction, or neither. Each arm has
-- 5292 people. 'shared' is a guaranteed lower bound on overlap.
def feasible (old newCount shared changes : Nat) : Prop :=
  ∃ both lost gained neither : Nat,
    shared ≤ both ∧ both + lost = old ∧ both + gained = newCount ∧
    both + lost + gained + neither = 5292 ∧ changes = lost + gained

-- Sharp relative to the two composite margins and overlap floors only.
-- No independence or nesting of event labels is assumed.
theorem classificationRange (drugFloor placeboFloor d : Nat)
    (hd : drugFloor ≤ 37) (hp : placeboFloor ≤ 52) :
    (∃ x y, feasible 37 87 drugFloor x ∧ feasible 52 136 placeboFloor y ∧
      d = x + y) ↔
    134 ≤ d ∧ d + 2 * (drugFloor + placeboFloor) ≤ 312 ∧ d % 2 = 0 := by
  constructor
  · rintro ⟨x, y, ⟨a,b,c,e,h₁,h₂,h₃,h₄,h₅⟩,
      ⟨f,g,h,i,h₆,h₇,h₈,h₉,h₁₀⟩, eq⟩
    omega
  · intro bounds
    let overlap := (312 - d) / 2
    let a := min 37 (overlap - placeboFloor)
    let b := overlap - a
    refine ⟨124 - 2*a, 188 - 2*b, ⟨a, 37-a, 87-a, 5168+a, ?_, ?_, ?_, ?_, ?_⟩,
      ⟨b, 52-b, 136-b, 5104+b, ?_, ?_, ?_, ?_, ?_⟩, ?_⟩ <;>
      dsimp [b,a,overlap] <;> omega

end GuidelineUse
