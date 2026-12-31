import Std

namespace Timing

-- Synthetic visits at week 4, 8 and 12. Same baseline and follow-up.
structure Path where
  baseline : Nat
  w4 : Nat
  w8 : Nat
  w12 : Nat

def first (x : Path) : Option Nat :=
  if x.w4 ≤ 10 then some 4 else if x.w8 ≤ 10 then some 8 else
    if x.w12 ≤ 10 then some 12 else none

def record (x : Path) :=
  (x.baseline, x.w12, (x.baseline - x.w12, 12), decide (x.w12 ≤ 10))

def gradual (x : Path) :=
  x.baseline ≥ x.w4 ∧ x.w4 ≥ x.w8 ∧ x.w8 ≥ x.w12

-- Even a monotone trajectory can cross at either visit.
def early : Path := ⟨25, 10, 9, 8⟩
def late : Path := ⟨25, 19, 13, 8⟩
theorem collision :
    gradual early ∧ gradual late ∧ record early = record late ∧
    first early = some 4 ∧ first late = some 12 := by
  unfold gradual
  decide

-- A nonremitter at exit can have crossed before a remitter at exit.
-- Same two baseline and exit scores, same average rates, opposite ordering.
def slower : Path := ⟨25, 17, 10, 14⟩
theorem reversal :
    record early = record late ∧ early.w12 < slower.w12 ∧
    first early = some 4 ∧ first slower = some 8 ∧ first late = some 12 := by decide
end Timing
