import Std
namespace Reties

-- Partition three survey lists by whether each ordered pair appears
-- throughout, at the ends only, at just one end, or at neither end.
theorem turnover (first last every gap lost newTies : Nat)
    (a : first = every + gap + lost)
    (b : last = every + gap + newTies)
    (x : first = 120) (y : last = 119)
    (z : every = 14) (w : every + gap = 29) :
    gap = 15 ∧ lost = 91 ∧ newTies = 90 := by omega

-- Two-list counting bounds given a union no larger than the capacity.
theorem overlapBound (first last capacity common : Nat)
    (fits : first + last ≤ capacity + common)
    (left : common ≤ first) (right : common ≤ last) :
    first + last - capacity ≤ common ∧ common ≤ min first last := by omega

-- Counting each helper slot once on both sides preserves any additive
-- sender/recipient score, even when the reports themselves change.
theorem exchange (i j a b : Int) :
    (i + a) + (j + b) = (i + b) + (j + a) := by omega
end Reties
