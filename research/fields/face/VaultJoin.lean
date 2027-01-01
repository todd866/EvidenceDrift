namespace VaultJoin
-- A single extra marker adds at most one close shape lead when all
-- such leads on its chromosome are separated by more than twice the radius.
theorem oneExtra (a b p r : Int)
    (apart : 2*r < b-a) (close : p-a ≤ r) : r < b-p := by omega
theorem closest : 133334925 - 133320335 = 14590 ∧ 14590 < 50000 := by decide
theorem spacing (a b p : Int) (sep : 268287 ≤ b-a)
    (close : p-a ≤ 100000) : 100000 < b-p :=
  oneExtra a b p 100000 (by omega) close
end VaultJoin
