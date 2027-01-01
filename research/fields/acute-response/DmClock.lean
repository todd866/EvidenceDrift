import Std
namespace DmClock

-- A common denominator N allows arbitrary rational precision.
-- Band p N x means x/N rounds to p tenths of a percent, including ties.
def Band (p N x : Nat) : Prop :=
  (2*p-1)*N ≤ 2000*x ∧ 2000*x ≤ (2*p+1)*N

theorem highRisk {N a b c d : Nat} (hN : 0 < N)
    (a5 : Band 884 N a) (b5 : Band 852 N b)
    (a8 : Band 717 N c) (b8 : Band 778 N d) :
    b < a ∧ c < d ∧ 0 < b ∧ 1000*c < 813*a ∧ 912*b < 1000*d := by
  unfold Band at *
  omega

-- Once positive, the early advantage cannot persist as a signed
-- advantage of the survival ratios over the next three years.
theorem ratioGap {N a b c d : Nat} (hN : 0 < N)
    (a5 : Band 884 N a) (b5 : Band 852 N b)
    (a8 : Band 717 N c) (b8 : Band 778 N d) :
    1000*(c*b) + 99*(a*b) < 1000*(d*a) := by
  obtain ⟨h, _, hb, hc, hd⟩ := highRisk hN a5 b5 a8 b8
  have u := Nat.mul_lt_mul_of_pos_right hc hb
  have v := Nat.mul_lt_mul_of_pos_right hd (Nat.lt_trans hb h)
  simp only [Nat.mul_assoc] at u v
  rw [Nat.mul_comm b a] at v
  omega

-- Distinct pseudo-counts yield the same two printed whole percentages.
def rounded (n x p : Nat) : Prop :=
  (2*p-1)*n ≤ 200*x ∧ 200*x < (2*p+1)*n
theorem nonunique : rounded 382 367 96 ∧ rounded 1299 1221 94 ∧
    rounded 382 365 96 ∧ rounded 1299 1227 94 := by
  unfold rounded
  decide
#print axioms highRisk
#print axioms ratioGap
#print axioms nonunique
end DmClock
