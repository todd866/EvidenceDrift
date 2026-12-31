import Std
namespace Chenega
-- At most one absence from each of clam harvest and king use,
-- none from shrimp use, one king harvester and four shrimp harvesters.
theorem minimum (miss hit : Nat) (all : miss + hit = 15)
    (bound : miss ≤ 1 + 1 + 0 + 1 + 4) : 8 ≤ hit := by omega

theorem ordering (early late a b : Nat) (e : early ≤ 3) (l : 8 ≤ late)
    (changes : a + b ≤ 4) : 15 * (early + a) < 14 * (late - b) := by omega

theorem coverage (n : Nat) (h : 14 ≤ n) :
    17 * (3 + (n - 14)) < 8 * n ↔ n ≤ 20 := by omega

theorem balance : 414 + 555 < 2484 + 4852 ∧
    414 + 555 + 23350 > 2484 + 4852 + 14590 := by decide
end Chenega
