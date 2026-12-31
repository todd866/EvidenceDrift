import Std
namespace Jomon

-- With one distinguished row per cell, deleting it gives a bijection
-- from selections hitting it to selections of one fewer ordinary row.
def choose : Nat → Nat → Nat
 | _, 0 => 1
 | 0, _ + 1 => 0
 | n+1, k+1 => choose n k + choose n (k+1)

theorem split (a b k l : Nat) :
    choose (a+1) (k+1) * choose (b+1) (l+1) =
    choose a k * choose b l + choose a k * choose b (l+1) +
    choose a (k+1) * choose b l + choose a (k+1) * choose b (l+1) := by
  rw [choose, choose, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.add_assoc (choose a k * choose b l + _)]

theorem matched :
    9 * (choose 2 1 * choose 5 1) = 2 * (choose 3 2 * choose 6 2) ∧
    9 * (choose 3 1 * choose 6 2 - choose 2 1 * choose 5 2) =
        5 * (choose 3 1 * choose 6 2) := by decide
end Jomon
