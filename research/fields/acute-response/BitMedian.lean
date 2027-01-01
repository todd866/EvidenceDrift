import Std
namespace BitMedian

/- A discrete finite horizon. Survival is scaled to nonnegative integer
   units, half is the target in the same units. -/
def FirstNearest (s : Nat → Nat) (half horizon k : Nat) : Prop :=
  k ≤ horizon ∧
  (∀ i, i ≤ horizon → s k - half ≤ s i - half) ∧
  (∀ i, i < k → s k - half < s i - half)

theorem endpoint (s : Nat → Nat) (half horizon k : Nat)
    (inRange : k ≤ horizon) (unreached : half < s k)
    (before : ∀ i, i < k → s k < s i)
    (plateau : ∀ i, k ≤ i → i ≤ horizon → s i = s k) :
    FirstNearest s half horizon k := by
  refine ⟨inRange, ?_, ?_⟩
  · intro i hi
    by_cases h : i < k
    · have := before i h
      omega
    · simp [plateau i (by omega) hi]
  · intro i hi
    have := before i hi
    omega

def cut (s : Nat → Nat) (k i : Nat) := if i < k then s i else 0

def FirstHit (s : Nat → Nat) (half k : Nat) : Prop :=
  s k ≤ half ∧ ∀ i, i < k → half < s i

theorem continueAt (s : Nat → Nat) (half horizon k : Nat)
    (above : ∀ i, i ≤ horizon → half < s i) (later : horizon < k) :
    (∀ i, i ≤ horizon → cut (fun j => s (min j horizon)) k i = s i) ∧
    FirstHit (cut (fun i => s (min i horizon)) k) half k := by
  constructor
  · intro i hi
    simp [cut, show i < k by omega, Nat.min_eq_left hi]
  · constructor
    · simp [cut]
    · intro i hi
      simp only [cut, hi, ite_true]
      exact above _ (Nat.min_le_right _ _)
end BitMedian
