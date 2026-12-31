import Std
namespace ScorePrice

-- a = prevalence × cost of missing a reference case
-- b = (1 - prevalence) × cost of a false positive
-- Any nonnegative rational pair can be scaled to integers.
def single (a b : Int) := 356*a - 174*b
def two (a b : Int) := 503*a - 257*b
def biFactor (a b : Int) := 486*a - 185*b

theorem frontier (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (486*a ≤ 185*b → single a b ≤ 0 ∧ two a b ≤ 0 ∧ biFactor a b ≤ 0) ∧
    (185*b ≤ 486*a → 17*a ≤ 72*b →
      0 ≤ biFactor a b ∧ single a b ≤ biFactor a b ∧ two a b ≤ biFactor a b) ∧
    (72*b ≤ 17*a → 0 ≤ two a b ∧ single a b ≤ two a b ∧ biFactor a b ≤ two a b) := by
  unfold single two biFactor
  omega

theorem single_never_best (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) (h : 0 < a + b) :
    single a b < 0 ∨ single a b < biFactor a b := by
  unfold single biFactor
  omega
end ScorePrice
