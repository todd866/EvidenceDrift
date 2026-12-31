import Std
namespace FishStore

-- Both decompositions in units of 1/204. Availability first at California's
-- conditional rate 1/3, or first at the Northwest rate 1.
theorem order : 29*6 - 1*17 = 41+116 ∧
    29*6 - 1*17 = 123+34 ∧
    29*6 - 3*17 = 3*41 := by decide

-- If only one California observation has an eligible counterpart, no
-- nonreused design can have more than one pair.
theorem limit (used : List Nat) (uniq : used.Nodup)
    (only : ∀ i ∈ used, i = 0) : used.length ≤ 1 := by
  match used with
  | [] => decide
  | [_] => simp
  | a :: b :: xs =>
    have h : a = b := (only a (by simp)).trans (only b (by simp)).symm
    exact False.elim ((List.nodup_cons.mp uniq).1 (by simp [h]))

-- For code 318 absence and egalitarianism are mutually exclusive.
theorem rank_from_absence (a b x y n : Nat)
    (left : a + x = n) (right : b + y = n) (more : b < a) : x < y := by omega
end FishStore
