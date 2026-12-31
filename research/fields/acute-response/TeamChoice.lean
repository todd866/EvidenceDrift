import Std
namespace TeamChoice

-- Percentages in tenths of a percent. Include both rounding boundaries.
def fits (k n p : Nat) : Prop :=
  0 < n ∧ k ≤ n ∧ (2*p-1)*n ≤ 2000*k ∧ 2000*k ≤ (2*p+1)*n

theorem columns (c i : Nat) (h : fits 26 c 491) (g : fits 22 i 407) :
    c = 53 ∧ i = 54 := by
  unfold fits at *
  omega

theorem noRecord (k : Nat) (h : fits k 41 634) :
    k = 26 ∧ (26+22)*41 < k*107 := by
  unfold fits at *
  omega

-- Even if all three explicit abstentions were recurrent cases,
-- counting them with the 107 cannot reverse the observed direction.
theorem sensitivity (k : Nat) (h : k ≤ 3) : (48+k)*41 < 26*110 := by
  omega

-- Compare observed agreement with two rules on a common set.
-- An individual receiving the same recommendation cancels exactly.
def score (observed suggested : Bool) (outcome : Int) :=
  if observed = suggested then outcome else -outcome

theorem contrast (a c t : Bool) (y : Int) :
    score t a y - score t c y = if a = c then 0 else 2 * score t a y := by
  cases a <;> cases c <;> cases t <;> simp [score] <;> omega
end TeamChoice
