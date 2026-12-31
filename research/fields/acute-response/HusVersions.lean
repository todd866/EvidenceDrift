import Std
namespace HusVersions
-- Tenths of a percent. Include either convention for ties.
def fits (x n p : Nat) : Prop :=
  (2*p-1)*n ≤ 2000*x ∧ 2000*x ≤ (2*p+1)*n

theorem guided (n a b : Nat) (lo : 0 < n) (hi : n ≤ 76)
    (h : fits a n 971) (g : fits b n 913) :
    n = 69 ∧ a = 67 ∧ b = 63 := by
  unfold fits at *
  have hcases : n = a + 1 ∨ n = a + 2 := by omega
  rcases hcases with e | e <;> subst n
  · have ha : a = 33 ∨ a = 34 := by omega
    rcases ha with h1 | h1 <;> omega
  · have ha : a = 66 ∨ a = 67 ∨ a = 68 := by omega
    rcases ha with h1 | h1 | h1 <;> omega

theorem standard (n a b : Nat) (lo : 0 < n) (hi : n ≤ 78)
    (h : fits a n 904) (g : fits b n 712) :
    (n = 52 ∧ a = 47 ∧ b = 37) ∨ (n = 73 ∧ a = 66 ∧ b = 52) := by
  unfold fits at *
  have hcases : n = a + 1 ∨ n = a + 2 ∨ n = a + 3 ∨ n = a + 4 ∨ n = a + 5 ∨ n = a + 6 ∨ n = a + 7 := by omega
  rcases hcases with e | e | e | e | e | e | e <;> subst n <;> omega

theorem threshold (g c : Nat) (hg : g ≤ 47) (hc : c ≤ 42) :
    (47-g)*67 < (42-c)*64 ↔ 461 + 64*c < 67*g := by omega

theorem moments :
    1+5+6 = 2+3+7 ∧ 1^2+5^2+6^2 = 2^2+3^2+7^2 ∧
    (47-6)*67 > 42*64 ∧ (47-7)*67 < 42*64 := by decide
end HusVersions
