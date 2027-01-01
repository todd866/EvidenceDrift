import Std
namespace TractMass
-- Write the missed probability as a/(a+b), with b the retained weight.
-- With a common denominator b, u is the observed count times the
-- unconditional short-length moment in fixed units.
theorem gap (a b u : Nat) :
    (a+b)*u = a*u + b*u := Nat.add_mul a b u

theorem strictGap (a b u : Nat) (hb : 0 < b) (hu : 0 < u) :
    a*u < (a+b)*u := by
  rw [gap]
  exact Nat.lt_add_of_pos_right (Nat.mul_pos hb hu)

-- Rounded bp bounds per detection in the 15/60 kb example.
theorem twofold (single mixed : Nat) (hs : single ≤ 149494)
    (hm : 305706 ≤ mixed) : 2*single < mixed := by omega
end TractMass
