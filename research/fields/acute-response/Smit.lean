import Std

-- Scale a column by a common positive denominator. A flag selects a row.
def picked : List (Int × Bool) → Int
  | [] => 0
  | (x,b)::xs => (if b then x else 0) + picked xs

def countPicked : List (Int × Bool) → Int
  | [] => 0
  | (_,b)::xs => (if b then 1 else 0) + countPicked xs

def excess (c : Int) : List (Int × Bool) → Int
  | [] => 0
  | (x,_)::xs => max (x-c) 0 + excess c xs

theorem cut_bound (c : Int) (xs : List (Int × Bool)) :
    picked xs ≤ countPicked xs * c + excess c xs := by
  induction xs with
  | nil => simp [picked, countPicked, excess]
  | cons p xs ih =>
    rcases p with ⟨x,b⟩
    cases b <;> simp only [picked, countPicked, excess, Bool.false_eq_true,
      ite_false, ite_true, Int.add_mul, Int.one_mul, Int.zero_mul] <;> omega

theorem fourteen (c : Int) (xs : List (Int × Bool))
    (n : countPicked xs = 14) (h : 14*c + excess c xs < 0) :
    picked xs < 0 := by
  have b := cut_bound c xs
  rw [n] at b
  omega
