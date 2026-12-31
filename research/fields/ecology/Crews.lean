import Std
namespace Crews
-- Seats still needed by the triple operator and by single operators
-- with 4, 5, 7 and (2 or 4) regulars respectively, at eight per boat.
theorem outside (triple four five seven last pool : Nat)
    (p : pool = 2 ∨ pool = 4)
    (a : 24 ≤ 10 + triple) (b : 8 ≤ 4 + four)
    (c : 5*8 ≤ 5*5 + five) (d : 2*8 ≤ 2*7 + seven)
    (e : 8 ≤ pool + last) :
    39 ≤ triple + four + five + seven + last ∧
    (pool = 2 → 41 ≤ triple + four + five + seven + last) := by omega
end Crews
