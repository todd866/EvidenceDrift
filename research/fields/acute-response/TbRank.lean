import Std
namespace TbRank

def count (xs : List Nat) (k : Nat) : Int :=
  match xs with
  | [] => 0
  | x :: tail => (if k ≤ x then 1 else 0) + count tail k

def value (w : Nat → Int) (x : Nat) : Nat → Int
  | 0 => 0
  | n+1 => value w x n + if n+1 ≤ x then w (n+1) else 0

def total (w : Nat → Int) (xs : List Nat) (n : Nat) : Int :=
  (xs.map (fun x => value w x n)).sum

theorem step (w : Nat → Int) (xs : List Nat) (n : Nat) :
    total w xs (n+1) = total w xs n + w (n+1) * count xs (n+1) := by
  induction xs with
  | nil => simp [total,count]
  | cons x xs ih =>
    change value w x (n+1) + total w xs (n+1) =
      value w x n + total w xs n + w (n+1) * count (x::xs) (n+1)
    rw [ih, value, count, Int.mul_add]
    by_cases h : n+1 ≤ x <;> simp [h] <;> omega

def contrast (w : Nat → Int) (xs ys : List Nat) : Nat → Int
  | 0 => 0
  | n+1 => contrast w xs ys n + w (n+1) * (count xs (n+1) - count ys (n+1))

theorem expand (w : Nat → Int) (xs ys : List Nat) (n : Nat) :
    total w xs n - total w ys n = contrast w xs ys n := by
  induction n with
  | zero =>
    have zero (zs : List Nat) : total w zs 0 = 0 := by
      induction zs with
      | nil => rfl
      | cons z zs ih =>
        change (0 : Int) + total w zs 0 = 0
        omega
    rw [zero,zero,contrast]; rfl
  | succ n ih =>
    rw [step,step,contrast,Int.mul_sub]
    omega

end TbRank
