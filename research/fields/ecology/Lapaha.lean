import Std
namespace Lapaha

-- Bounds on represented tools when each is confined to one context.
theorem sourceShift (earlyS earlyOther lateS lateOther : Nat)
    (a : earlyS ≤ 2) (b : 3 ≤ earlyOther)
    (c : 5 ≤ lateS) (d : lateOther ≤ 5) :
    earlyS * lateOther < lateS * earlyOther := by
  have h := Nat.mul_le_mul a d
  have k := Nat.mul_le_mul c b
  omega

-- Even assigning all seven uncertain pieces to earlier imports falls short.
theorem surface (k : Nat) (h : k ≤ 7) :
    (14 + k)*44 < 29*49 := by omega

-- Reclassification on the production side, low group of five.
theorem threshold (u : Nat) :
    5*5 ≤ u*9 ↔ 3 ≤ u := by omega
end Lapaha
