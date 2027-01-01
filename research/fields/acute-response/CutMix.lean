import Std
namespace CutMix

-- Each element is the score of one reference-positive person.
def hits (k : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (if k ≤ x then 1 else 0) + hits k xs

theorem nested (a b : Nat) (h : a ≤ b) (xs : List Nat) :
    hits b xs ≤ hits a xs := by
  induction xs with
  | nil => simp [hits]
  | cons x xs ih =>
    simp only [hits]
    split <;> split <;> omega

-- Exact displayed proportions. Sampling error and rounding are outside this claim.
theorem incompatible (xs : List Nat) (hn : 0 < xs.length)
    (h10 : 100 * hits 10 xs = 82 * xs.length)
    (h11 : 100 * hits 11 xs = 83 * xs.length) : False := by
  have h := nested 10 11 (by decide) xs
  omega

-- Per 100 cases and 900 noncases, a false positive costs one unit.
theorem restrictedDominance (w : Nat) : 17*w + 108 < 18*w + 126 := by omega
theorem completeTradeoff (w : Nat) :
    (17*w + 135 < 24*w + 108) ↔ 27 < 7*w := by omega
#print axioms incompatible
#print axioms completeTradeoff
end CutMix
