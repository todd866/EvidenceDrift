import Std
namespace GuidedPolicy
-- Parent and subgroup completers within the same reported ITT population.
-- Bound is conditional on common membership and arm identity.
theorem shared (g c : Nat) (a : 560+357 ≤ 760+g)
    (b : 607+430 ≤ 781+c) : 413 ≤ g+c := by omega

-- Counts compatible with percentages rounded to one decimal place.
def fits (events n tenths : Nat) : Prop :=
  (2*tenths-1)*n ≤ 2000*events ∧ 2000*events ≤ (2*tenths+1)*n

theorem wrongPopulation :
    ¬ fits 205 357 270 ∧ ¬ fits 148 430 190 ∧
    ¬ fits 138 357 182 ∧ ¬ fits 83 430 107 := by
  unfold fits
  decide
end GuidedPolicy

namespace GuidedPolicy
-- After clearing common denominators, A and B are the MH odds sums.
-- Adding the common event product C gives the two MH risk sums.
theorem products (a b c d : Nat) :
    a*(c+d) = a*d + a*c ∧ c*(a+b) = b*c + a*c := by
  simp [Nat.mul_add, Nat.mul_comm, Nat.add_comm]

theorem shrink (A B C : Nat) (h : B < A) (p : 0 < C) :
    B+C < A+C ∧ (A+C)*B < A*(B+C) := by
  constructor
  · omega
  · rw [Nat.add_mul, Nat.mul_add, Nat.mul_comm C B]
    exact Nat.add_lt_add_left (Nat.mul_lt_mul_of_pos_right h p) _
end GuidedPolicy
