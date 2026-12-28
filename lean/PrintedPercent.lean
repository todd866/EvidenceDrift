/- A whole percent p describes k events among n participants. Allow ties
in either direction by multiplying |100 k / n - p| ≤ 1/2 through by 2 n.
The denominator and rounding convention must come from the source. -/
namespace PrintedPercent

def compatible (p n k : Nat) : Prop :=
  0 < n ∧ k ≤ n ∧
  2 * p * n ≤ 2 * k * 100 + n ∧ 2 * k * 100 ≤ 2 * p * n + n

theorem percentAsCount (p n : Nat) (hn : 100 < n) (h : compatible p n p) :
    2 * p * (n - 100) ≤ n := by
  have lo := h.2.2.1
  have expand : 2 * p * n = 2 * p * (n - 100) + 2 * p * 100 := by
    rw [← Nat.mul_add, Nat.sub_add_cancel (Nat.le_of_lt hn)]
  rw [expand] at lo
  omega

theorem sixPercent (k : Nat) : compatible 6 208 k ↔ k = 12 ∨ k = 13 := by
  unfold compatible
  omega

theorem twoPercent (k : Nat) : compatible 2 200 k ↔ 3 ≤ k ∧ k ≤ 5 := by
  unfold compatible
  omega

theorem neitherCount : ¬ compatible 6 208 6 ∧ ¬ compatible 2 200 2 := by
  rw [sixPercent, twoPercent]
  decide

end PrintedPercent
