import Std

namespace NodeStage

-- Partition each marker group by stage and nodal status.
structure Cells where
  earlyYes : Nat
  earlyNo : Nat
  lateYes : Nat
  lateNo : Nat

def Fits (c : Cells) (early late yes no : Nat) : Prop :=
  c.earlyYes + c.earlyNo = early ∧ c.lateYes + c.lateNo = late ∧
  c.earlyYes + c.lateYes = yes ∧ c.earlyNo + c.lateNo = no

theorem bounds (p m : Cells) (hp : Fits p 30 25 42 13) (hm : Fits m 14 9 10 13) :
    17 ≤ p.earlyYes ∧ 1 ≤ m.earlyYes ∧
    18 ≤ p.earlyYes + m.earlyYes ∧ p.earlyYes + m.earlyYes ≤ 40 := by
  unfold Fits at *
  omega

theorem noCommonStaging (p m : Cells) (hp : Fits p 30 25 42 13)
    (hm : Fits m 14 9 10 13) (rule : p.earlyYes + m.earlyYes = 0) : False := by
  have h := bounds p m hp hm
  omega

example : Fits ⟨17,13,25,0⟩ 30 25 42 13 ∧ Fits ⟨1,13,9,0⟩ 14 9 10 13 := by simp [Fits]
example : Fits ⟨30,0,12,13⟩ 30 25 42 13 ∧ Fits ⟨10,4,0,9⟩ 14 9 10 13 := by simp [Fits]

def cost (a b : Nat) := (a - b) + (b - a)

-- At minimal absolute count change the two repaired margins coincide.
theorem tightRepair (a n i j : Nat) (gap : a ≤ n) (rule : j ≤ i)
    (budget : cost a i + cost n j ≤ n - a) :
    i = j ∧ a ≤ i ∧ i ≤ n ∧ cost a i + cost n j = n - a := by
  unfold cost at *
  omega

theorem direction (p m : Nat) (hp : 25 ≤ p) (hm : m ≤ 10) :
    55 * m < 23 * p := by omega
-- Both row labels reversed. These witnesses give zero conflicts.
example : Fits ⟨0,25,13,17⟩ 25 30 13 42 ∧ Fits ⟨0,9,13,1⟩ 9 14 13 10 := by simp [Fits]
end NodeStage
