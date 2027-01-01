import Std

namespace MrPath

-- On an integer score grid, upward and downward movement in each linked row.
def up (x y : Int) := max (y - x) 0
def down (x y : Int) := max (x - y) 0

theorem totalMovement (xs : List (Int × Int)) :
    (xs.map (fun p => up p.1 p.2 + down p.1 p.2)).sum =
    (xs.map Prod.fst).sum - (xs.map Prod.snd).sum +
    2 * (xs.map (fun p => up p.1 p.2)).sum := by
  induction xs with
  | nil => simp
  | cons p ps ih =>
    simp only [List.map_cons, List.sum_cons]
    rw [ih]
    unfold up down
    omega

-- Every increase starts below the cut or finishes above it.
def hit (p : Prop) [Decidable p] : Nat := if p then 1 else 0

theorem cutBound (xs : List (Int × Int)) (k : Int) :
    (xs.map (fun p => hit (p.1 < p.2))).sum ≤
    (xs.map (fun p => hit (p.1 < k))).sum +
    (xs.map (fun p => hit (p.2 > k))).sum := by
  induction xs with
  | nil => simp
  | cons p ps ih =>
    have point : hit (p.1 < p.2) ≤ hit (p.1 < k) + hit (p.2 > k) := by
      unfold hit
      split <;> split <;> split <;> omega
    simp only [List.map_cons, List.sum_cons]
    omega

end MrPath
