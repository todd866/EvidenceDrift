import Std
namespace CodeReturn

-- Hidden circumstances can agree on every message initially supplied.
-- A transcript-only deterministic exchange cannot separate them.
def loop {S : Type} (step : S → S) (s : S) : Nat → S
  | 0 => s
  | n+1 => step (loop step s n)

theorem noNewSource {X S : Type} (record : X → S) (step : S → S)
    (x y : X) (same : record x = record y) (n : Nat) :
    loop step (record x) n = loop step (record y) n := by rw [same]

-- Independent checking can separate states, but an identical history
-- cannot force the correct answer in both.
theorem lostDistinction {X S : Type} (record : X → S) (step : S → S)
    (answer : S → Bool) (truth : X → Bool) (x y : X)
    (same : record x = record y) (diff : truth x ≠ truth y) (n : Nat) :
    answer (loop step (record x) n) ≠ truth x ∨
    answer (loop step (record y) n) ≠ truth y := by
  rw [same]
  by_cases h : answer (loop step (record y) n) = truth x
  · exact Or.inr (h ▸ diff)
  · exact Or.inl h

-- Integer-scaled comparison after squaring the nonnegative terms
-- in the spectral condition. A = gain numerator and C = correction
-- numerator in a common unit. D is strictly positive refresh.
theorem gain (A C D K : Nat) (hd : 0 < D) :
    K + 4 * D * A > K + 4 * D * C ↔ A > C := by
  have hp : 0 < 4 * D := by omega
  exact Nat.add_lt_add_iff_left.trans (Nat.mul_lt_mul_left hp)

#print axioms noNewSource
#print axioms lostDistinction
#print axioms gain
end CodeReturn
