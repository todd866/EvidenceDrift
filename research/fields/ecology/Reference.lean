import Std
namespace Reference

-- x is a rear-balanced object's width location, y belongs to a
-- non-rear-balanced object. Predict rear balance iff location > t.
def miss (x y t : Nat) := (if x > t then 0 else 1) + (if y > t then 1 else 0)

theorem crossed (x y t : Nat) (order : x ≤ y) : 1 ≤ miss x y t := by
  unfold miss
  split <;> split <;> omega

theorem eight (t : Nat) :
    8 ≤ miss 25 41 t + miss 38 44 t + miss 38 45 t + miss 47 48 t +
        miss 47 55 t + miss 50 58 t + miss 50 59 t + miss 50 61 t := by
  have a := crossed 25 41 t (by decide)
  have b := crossed 38 44 t (by decide)
  have c := crossed 38 45 t (by decide)
  have d := crossed 47 48 t (by decide)
  have e := crossed 47 55 t (by decide)
  have f := crossed 50 58 t (by decide)
  have g := crossed 50 59 t (by decide)
  have h := crossed 50 61 t (by decide)
  omega
end Reference
