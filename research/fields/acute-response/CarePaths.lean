import Std
namespace CarePaths

-- Two binary histograms at one fixed baseline. At depth zero d is
-- the difference in cell counts. At each split the differences in
-- corresponding child cells have opposite signs (equal deleted margins).
inductive Alternating : Nat → Nat → Nat → Int → Prop where
  | leaf (a b : Nat) : Alternating 0 a b ((a : Int) - b)
  | split {k a b c e : Nat} {d : Int} :
      Alternating k a b d → Alternating k c e (-d) →
      Alternating (k+1) (a+c) (b+e) d

theorem mass {k a b : Nat} {d : Int} (h : Alternating k a b d) :
    2^k * d.natAbs ≤ a+b := by
  induction h with
  | leaf => simp only [Nat.pow_zero, Nat.one_mul]; omega
  | @split k a b c e d _ _ l r =>
    rw [Int.natAbs_neg] at r
    rw [Nat.pow_succ, Nat.mul_comm _ 2, Nat.mul_assoc]
    omega

theorem block {n : Nat} {d : Int} (h : Alternating 6 n n d) :
    32 * d.natAbs ≤ n := by
  have h' := mass h
  change 64 * d.natAbs ≤ n+n at h'
  omega

theorem first_visit {n : Nat} {d : Int} (h : Alternating 5 n n d) :
    16 * d.natAbs ≤ n := by
  have h' := mass h
  change 32 * d.natAbs ≤ n+n at h'
  omega
end CarePaths
