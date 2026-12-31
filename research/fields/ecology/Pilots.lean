import Std
namespace Pilots

-- Numerators for probability of at least two observations, denominator 2*8^n.
def regular (n : Nat) := (4^n - 3^n - n*3^(n-1))*2^n
def fresh (n : Nat) := 2*(8^n - 7^n - n*7^(n-1))

theorem reversal : regular 10 > fresh 10 ∧ regular 11 < fresh 11 := by decide

-- Sample variance in squared mentions is (8*sum of squares - sum^2)/56.
theorem spread : 25^2*56 < 8*10589-219^2 ∧ 8*10589-219^2 < 26^2*56 := by decide
end Pilots
