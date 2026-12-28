/- On a symmetric continuous reference distribution, suppose that q is the
two-sided p-value in integer units of a chosen scale. Keep the directional
value in doubled units so that halving introduces no rounding. The signs
are inputs. This does not establish that a test is calibrated. -/
namespace DirectionalTest

def left (negative : Bool) (q scale : Nat) : Nat :=
  if negative then q else 2 * scale - q

def flipped (otherPositive : Bool) (p scale : Nat) : Nat :=
  if otherPositive then 2 * scale - p else p

theorem fixedTail (neg : Bool) (q scale cutoff : Nat)
    (hq : q ≤ scale) (hc : 2 * cutoff ≤ scale) :
    left neg q scale < 2 * cutoff ↔ neg = true ∧ q < 2 * cutoff := by
  cases neg <;> simp [left] <;> omega

theorem otherSignChangesDecision (neg otherPositive : Bool) (q scale cutoff : Nat)
    (hq : q ≤ scale) (hc : 2 * cutoff ≤ scale) :
    (decide (left neg q scale < 2 * cutoff) ≠
     decide (flipped otherPositive (left neg q scale) scale < 2 * cutoff)) ↔
      otherPositive = true ∧ q < 2 * cutoff := by
  cases neg <;> cases otherPositive <;> simp [left,flipped] <;> omega

end DirectionalTest
