import Std
namespace RopeWatch

-- Ineffective contacts which also occurred in diverted trials add no false alarm.
theorem near (ineffective both missed : Int) (a : 0 ≤ both)
    (b : both ≤ ineffective) (c : ineffective ≤ 1) (m : missed ≤ 43) :
    0 < 45 - missed - (ineffective - both) := by omega

theorem far (d ineffective both : Int) (lo : 16 ≤ d) (hi : d ≤ 17)
    (a : 31 ≤ ineffective) (b : ineffective ≤ 32)
    (c : 0 ≤ both) (e : both ≤ d) :
    -16 ≤ d - (ineffective - both) ∧ d - (ineffective - both) ≤ 3 := by omega

theorem joint (d nearBoth farBoth : Int) (lo : 16 ≤ d) (hi : d ≤ 17)
    (a : 0 ≤ nearBoth) (b : nearBoth ≤ 1) (c : 0 ≤ farBoth) (e : farBoth ≤ d) :
    29 ≤ 45 + d - (32 - nearBoth - farBoth) ∧
    45 + d - (32 - nearBoth - farBoth) ≤ 48 := by omega
end RopeWatch

namespace RopeWatch
-- r/s is the positive cost of a wasted approach relative to a missed chance.
-- With complete detection the cue rule loses only on false alerts.
theorem farThreshold (r s : Nat) (hs : 0 < s) :
    (∀ d f : Nat, 16 ≤ d → d ≤ 17 → f ≤ 32 →
       f*s < min (d*r) ((119-d)*s)) ↔ 2*s < r := by
  constructor
  · intro h
    have H := h 16 32 (by decide) (by decide) (by decide)
    omega
  · intro h d f hd u v
    have a := Nat.mul_le_mul_right s v
    have b := Nat.mul_le_mul_right r hd
    have c := Nat.mul_le_mul_right s (show 102 ≤ 119 - d by omega)
    omega
end RopeWatch
