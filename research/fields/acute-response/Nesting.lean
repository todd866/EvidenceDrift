import Std

-- A common visit, baseline and patient. Covers the alternate cutoff of 8 too.
theorem remission_implies_response (baseline followup : Nat)
    (entry : 18 < baseline) (remission : followup ≤ 8) :
    2 * followup ≤ baseline := by omega

-- Counts in a common 2 x 2 table with no remission-only cell.
def nested (response remission : Nat) := ∃ extra : Nat, response = remission + extra
example : ¬ nested 38 52 ∧ ¬ nested 34 35 := by unfold nested; omega
example : nested 59 35 ∧ nested 47 22 := ⟨⟨24,rfl⟩,⟨25,rfl⟩⟩

-- At least 15 aggregate count units must move if all shared assumptions hold.
theorem lower_bound (a b c d : Int) (h : a ≥ b) (k : c ≥ d) :
    15 ≤ (a-38)+(52-b)+(c-34)+(35-d) := by omega
