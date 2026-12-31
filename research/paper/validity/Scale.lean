import Std
namespace Scale

-- Synthetic measurements, in millimetres. For a group of two people with
-- reference heights 60 and 120, (x/60 + y/120)/2 = (2*x + y)/240.
def relativeNumerator (x y : Nat) := 2*x + y

-- Swapping which reference height goes with which observed deficit preserves
-- the raw group distribution, including every raw-scale test statistic.
theorem oppositeRank :
    32 + 12 = 12 + 32 ∧ 11 + 31 = 31 + 11 ∧
    32 + 12 = 2*22 ∧ 11 + 31 = 2*21 ∧
    relativeNumerator 32 12 > relativeNumerator 11 31 ∧
    relativeNumerator 12 32 < relativeNumerator 31 11 := by decide

-- x,y are the first group's deficits at the two reference heights.
-- a,b are the second group's in the same order.
theorem noConversion (f : Nat → Nat → Nat → Nat → Bool) :
    ¬ (∀ x y a b : Nat, x ≤ 60 → y ≤ 120 → a ≤ 60 → b ≤ 120 →
       (f (min x y) (max x y) (min a b) (max a b) = true ↔
        relativeNumerator x y > relativeNumerator a b)) := by
  intro h
  have first := (h 32 12 11 31 (by decide) (by decide) (by decide) (by decide)).2 (by decide)
  have second := (h 12 32 31 11 (by decide) (by decide) (by decide) (by decide)).1 first
  exact (by decide : ¬ relativeNumerator 12 32 > relativeNumerator 31 11) second

-- In contrast, if the same positive divisor applies to every observation,
-- raw and relative order always agree after cross-multiplication.
theorem commonScale (x y s : Nat) (hs : 0 < s) : x*s < y*s ↔ x < y :=
  Nat.mul_lt_mul_right hs

#print axioms noConversion
#print axioms oppositeRank
#print axioms commonScale
end Scale
