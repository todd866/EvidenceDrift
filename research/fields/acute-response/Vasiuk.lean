import Std

namespace Vasiuk

-- t is a percentage in tenths. Include ties conservatively.
def matchesPct (x n t : Nat) : Prop :=
  (2*t-1)*n ≤ 2000*x ∧ 2000*x ≤ (2*t+1)*n

theorem unique_table (tp fp fn tn : Nat)
    (total : tp+fp+fn+tn = 108)
    (screen : matchesPct (tp+fp) 108 454)
    (sens : matchesPct tp (tp+fn) 862)
    (spec : matchesPct tn (tn+fp) 696) :
    tp = 25 ∧ fp = 24 ∧ fn = 4 ∧ tn = 55 := by
  simp only [matchesPct, Nat.reduceMul, Nat.reduceAdd, Nat.reduceSub] at screen sens spec
  omega

-- k of the 15 additional reference positives were screen positive.
theorem broad (b : Nat) :
    (∃ k : Nat, k ≤ 24 ∧ 15-k ≤ 55 ∧ k ≤ 15 ∧ b = 25+k) ↔
    25 ≤ b ∧ b ≤ 40 := by
  constructor
  · rintro ⟨k,_,_,_,_⟩
    omega
  · intro h
    exact ⟨b-25, by omega, by omega, by omega, by omega⟩

-- Necessary inequality after clearing denominators in the Wald bound
-- n * 1.38^2 >= 3.92^2 * (4 + 3.735^2/2).
theorem minimum_n (n : Nat)
    (bound : 392^2 * (8 * 1000^2 + 3735^2) ≤ 138^2 * 2 * 1000^2 * n) :
    89 ≤ n := by
  simp only [Nat.reducePow, Nat.reduceMul, Nat.reduceAdd] at bound
  omega
end Vasiuk
