import Std
namespace CtRisk

-- Last drop spans 33..41 pixels out of 198..204 remaining.
-- r is the number at risk, d events, and at least six survive this drop.
theorem tail (r d : Nat) (survive : d+6 ≤ r)
    (lo : 33*r ≤ 204*d) (hi : 198*d ≤ 41*r) : 10 ≤ r := by
  have two : 2 ≤ d := by omega
  omega

-- Before the three middle drops at least three earlier events and three
-- censors have left a group of at most 27. Every drop has at least one event.
theorem middle (a b c x y z : Nat) (start : a ≤ 21)
    (ab : b+x ≤ a) (bc : c+y ≤ b)
    (px : 1 ≤ x) (py : 1 ≤ y) (pz : 1 ≤ z)
    (hx : 252*x ≤ 22*a) (hy : 234*y ≤ 22*b) (hz : 216*z ≤ 22*c) :
    x = 1 ∧ y = 1 ∧ z = 1 := by omega

-- r is at risk for the last drop. With three intervening censors,
-- the middle risk sets are at least r+6, r+5, r+4.
-- Three single events lose at most 3/(r+6) of starting survival.
theorem incompatible (r d : Nat) (survive : d+6 ≤ r)
    (lo : 33*r ≤ 204*d) (hi : 198*d ≤ 41*r)
    (loss : 50*(r+6) ≤ 258*3) : False := by
  have h := tail r d survive lo hi
  omega

-- Table 2 HBsAg row, in thousandths, allowing half a last digit.
theorem reversed (estimate upper : Nat) (h : 1195 ≤ estimate)
    (u : upper ≤ 1185) : upper < estimate := by omega
end CtRisk

namespace CtRisk
-- The three single-event retention fractions telescope from below.
theorem retain (a b c : Nat) (ha : 16 ≤ a) (hb : 15 ≤ b) (hc : 14 ≤ c) :
    13 * (a*b*c) ≤ 16 * ((a-1)*(b-1)*(c-1)) := by
  have h₁ : 15*a ≤ 16*(a-1) := by omega
  have h₂ : 14*b ≤ 15*(b-1) := by omega
  have h₃ : 13*c ≤ 14*(c-1) := by omega
  calc
    _ = (13*c)*(a*b) := by ac_rfl
    _ ≤ (14*(c-1))*(a*b) := Nat.mul_le_mul_right _ h₃
    _ = (14*b)*(a*(c-1)) := by ac_rfl
    _ ≤ (15*(b-1))*(a*(c-1)) := Nat.mul_le_mul_right _ h₂
    _ = (15*a)*((b-1)*(c-1)) := by ac_rfl
    _ ≤ (16*(a-1))*((b-1)*(c-1)) := Nat.mul_le_mul_right _ h₁
    _ = _ := by ac_rfl

theorem conflict (a b c x y z r d : Nat) (start : a ≤ 21)
    (ab : b+x ≤ a) (bc : c+y ≤ b) (cr : r+3+z ≤ c)
    (px : 1 ≤ x) (py : 1 ≤ y) (pz : 1 ≤ z)
    (hx : 252*x ≤ 22*a) (hy : 234*y ≤ 22*b) (hz : 216*z ≤ 22*c)
    (survive : d+6 ≤ r) (lo : 33*r ≤ 204*d) (hi : 198*d ≤ 41*r)
    (loss : 258*((a-x)*(b-y)*(c-z)) ≤ 208*(a*b*c)) : False := by
  obtain ⟨rfl,rfl,rfl⟩ := middle a b c x y z start ab bc px py pz hx hy hz
  have ht := tail r d survive lo hi
  have h := retain a b c (by omega) (by omega) (by omega)
  have hp : 0 < a*b*c := Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega)
  omega
end CtRisk
