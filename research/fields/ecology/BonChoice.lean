import Std

namespace BonChoice

-- Expected change in approaches to the assigned hinderer.
-- At a tied baseline the two possible role labels cancel in expectation.
def change (a b : Int) : Int :=
  if a < 2 then b - a else if a > 2 then a - b else 0

theorem swap_nonnegative (a b : Int) :
    0 ≤ change a b + change b a := by
  unfold change
  repeat' first | omega | split

theorem reversal (a b : Int) (ha : a < 2) (hb : b > 2) :
    change a b + change b a = 2 * (b-a) := by
  unfold change
  repeat' first | omega | split

-- One term per distinct pair in the published S3 aggregate.
def twice (a b : Int) := change a b + change b a
example : 3 * twice 0 1 + twice 0 2 + twice 1 0 + 4 * twice 1 1 +
    twice 1 2 + twice 1 3 + 2 * twice 2 1 + twice 2 2 +
    3 * twice 2 3 + twice 2 4 = 2 * 7 := by decide

end BonChoice
