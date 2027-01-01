import Std
namespace GulfMargin

-- Reuse each path to the open sea as water rises, provided its cells
-- remain passable. Nearby dry land must also clear the highest water.
theorem persistent (elevation low high level : Int) (path : List Int)
    (dry : high < elevation) (a : low ≤ level) (b : level ≤ high)
    (wet : ∀ z ∈ path, z ≤ low) :
    level < elevation ∧ ∀ z ∈ path, z ≤ level := by
  constructor
  · omega
  · intro z hz
    exact Int.le_trans (wet z hz) a

-- Best fit among sites that work every time cannot exceed the best
-- time-specific fit at any one date.
theorem fixedBound (score : Nat → Int) (admissible : Nat → Nat → Prop)
    (fixed chosen date : Nat) (allDates : ∀ t, admissible fixed t)
    (best : ∀ i, admissible i date → score i ≤ score chosen) :
    score fixed ≤ score chosen := best fixed (allDates date)
end GulfMargin
