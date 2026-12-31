import Std
namespace BasketED
-- Percentages in tenths, nearest rounding (include either tie).
def fits (events n pct : Nat) : Prop :=
  (2*pct-1)*n ≤ 2000*events ∧ 2000*events ≤ (2*pct+1)*n

theorem armSizes (n m : Nat) (a : fits 5 n 278) (b : fits 6 m 353) :
    n = 18 ∧ m = 17 := by unfold fits at *; omega

-- Equal counts need not mean identical cases. Suppose every psychiatric
-- emergency user is contained in the all-cause set in each arm.
theorem otherOnly (a b : Nat) (ha : a+1=5) (hb : b+1=6) :
    a+b=9 := by omega

-- The two proposed denominators move the first row toward the null.
theorem contrast : 5*17*17*6 < 5*18*18*6 ∧ 5*18 < 6*17 := by decide
end BasketED

namespace BasketED
-- Any one patient at the stated maximum plus one visit for every other
-- affected person. A rounded mean puts an upper bound on the total.
theorem impossible (n high users mean total : Nat) (hn : n ≤ 20)
    (lo : high + users ≤ total + 1)
    (hi : 200*total ≤ (2*mean+1)*n)
    (row : (high=20 ∧ users=10 ∧ mean=90) ∨
           (high=7 ∧ users=4 ∧ mean=25) ∨
           (high=8 ∧ users=5 ∧ mean=40) ∨
           (high=9 ∧ users=6 ∧ mean=45)) : False := by
  rcases row with h|h|h|h <;> rcases h with ⟨rfl,rfl,rfl⟩ <;> omega
end BasketED
