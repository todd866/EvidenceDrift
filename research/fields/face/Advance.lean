import Std
namespace Advance

-- Each entry is compression at a fixed eye compression and zero advance,
-- scaled to a common integer grid. Earlier contact with the eye reduces
-- how far the bone springs have been engaged.
def work (s : Nat) : List Nat → Nat
 | [] => 0
 | x :: xs => (x-s)*(x-s) + work s xs

theorem monotone (xs : List Nat) (a b : Nat) (h : a ≤ b) :
    work b xs ≤ work a xs := by
  induction xs with
  | nil => simp [work]
  | cons x xs ih =>
    have h' : x-b ≤ x-a := by omega
    exact Nat.add_le_add (Nat.mul_le_mul h' h') ih

theorem persists (xs : List Nat) (a b eye budget : Nat) (h : a ≤ b)
    (loss : work a xs + eye < budget) : work b xs + eye < budget := by
  have := monotone xs a b h
  omega
end Advance
