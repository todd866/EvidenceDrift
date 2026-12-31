import Std
namespace HapFlow

-- Counts compatible with whole-percent labels in Figure 3.
def rounds (count total pct : Nat) : Prop :=
  (2*pct-1)*total ≤ 200*count ∧ 200*count ≤ (2*pct+1)*total

-- Even assigning no additional recoveries to unobserved people,
-- observed strict recoveries could not disappear in an imputed count.
theorem labels (c h : Nat) (a : rounds c 225 30) (b : rounds h 213 48) :
    67 ≤ c ∧ c ≤ 68 ∧ 102 ≤ h ∧ h ≤ 103 ∧ c > 33 ∧ h > 64 := by
  unfold rounds at *
  omega

-- Synthetic joint tables per 100 using the displayed percentages.
-- Rows and columns ordered both, early only, late only, neither.
-- x = early-only on training among the 38 who remit early either way.
-- First eight relapsers are taken from the control early-only row.
def pair (x : Nat) : List (List Nat) :=
  [[30-(x-8),x-8,0,0], [8-min x 8,min x 8,0,0],
   [0,0,15,1], [10+x,17-x,0,19]]

def totals (a : List (List Nat)) := a.map List.sum
def cols (a : List (List Nat)) :=
  (List.range 4).map fun i => (a.map fun row => row[i]?.getD 0).sum
def amongBoth (x : Nat) := (x-8)+min x 8

theorem identical :
    totals (pair 0) = [30,8,16,46] ∧ totals (pair 17) = [30,8,16,46] ∧
    cols (pair 0) = [48,17,15,20] ∧ cols (pair 17) = [48,17,15,20] ∧
    amongBoth 0 < 8 ∧ amongBoth 17 > 8 := by decide
end HapFlow
