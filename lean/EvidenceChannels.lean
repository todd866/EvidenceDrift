namespace EvidenceChannels

-- Counts or common-denominator masses. A posting is observed. A reference
-- alone leaves open whether the linked article actually reports results.
structure Route where
  posted : Nat
  linkOnly : Nat

def feasible (r : Route) (x : Nat) : Prop :=
  ∃ verified ≤ r.linkOnly, x = r.posted + verified

-- Every integer difference inside the bounds is attainable. A negative
-- difference favours the second group. Outside channels are not covered.
theorem gapRange (a b : Route) (d : Int) :
    (∃ x y, feasible a x ∧ feasible b y ∧ (x : Int) - y = d) ↔
      (a.posted : Int) - (b.posted + (b.linkOnly : Int)) ≤ d ∧
      d ≤ (a.posted : Int) + a.linkOnly - b.posted := by
  constructor
  · rintro ⟨x, y, ⟨u, hu, hx⟩, ⟨v, hv, hy⟩, hd⟩
    omega
  · intro h
    let s := d - (a.posted : Int) + b.posted
    refine ⟨a.posted + s.toNat, b.posted + (-s).toNat,
      ⟨s.toNat, ?_, rfl⟩, ⟨(-s).toNat, ?_, rfl⟩, ?_⟩ <;> dsimp [s] <;> omega

-- An evaluator receives identical metadata under both endpoint choices.
-- At least one absolute error is half the total unresolved mass or worse.
theorem unavoidableError (a b : Route) (guess : Int) :
    let lo := (a.posted : Int) - b.posted - b.linkOnly
    let hi := (a.posted : Int) + a.linkOnly - b.posted
    (a.linkOnly : Int) + b.linkOnly ≤ 2 * (guess - lo) ∨
    (a.linkOnly : Int) + b.linkOnly ≤ 2 * (hi - guess) := by
  dsimp
  omega

-- Rounding-safe sign test. The inputs are gaps in millionths of a unit.
-- For every posted gap in [212601,212603] and link gap in [-114782,-114779],
-- a policy choosing one source flips between weights 35% and 36%.
def mix (w r p : Int) := w*r + (100-w)*p

theorem channelSwitch (r p : Int)
    (hr : 212601 ≤ r ∧ r ≤ 212603) (hp : -114782 ≤ p ∧ p ≤ -114779) :
    mix 35 r p < 0 ∧ 0 < mix 36 r p := by
  unfold mix
  omega

-- Remove false links in the low-p stratum and recover missed links
-- in the high-p stratum. Denominators stay fixed.
theorem eraseGap (falseLow missedHigh : Nat)
    (hf : falseLow ≤ 237) (_hm : missedHigh ≤ 412) :
    (237 - falseLow) * 692 ≤ (280 + missedHigh) * 392 ↔
      54244 ≤ 692 * falseLow + 392 * missedHigh := by
  omega

theorem oneWayThresholds (x : Nat) :
    ((237 - x) * 692 ≤ 280 * 392 ↔ 79 ≤ x) ∧
    (237 * 692 ≤ (280 + x) * 392 ↔ 139 ≤ x) := by
  omega

end EvidenceChannels
