import Std
namespace RanisClock

-- Years before present. Combining extreme endpoints carries no coverage claim.
theorem pulse (date g : Nat) (a : 43400 ≤ date) (b : date ≤ 46580)
    (c : 56 ≤ g) (d : g ≤ 98) :
    45024 ≤ date + 29*g ∧ date + 29*g ≤ 49422 := by omega

-- Time in tenths of a generation, distance in km, displacement in km/generation.
-- 29.1 generations rounds the longer 90%-before-departure budget upward.
theorem gulf (km speed time : Nat) (d : 4547 ≤ km) (t : time ≤ 291)
    (route : 10*km ≤ speed*time) : 157 ≤ speed := by
  have h := Nat.mul_le_mul_left speed t
  omega

theorem residence (km speed time : Nat) (d : 4547 ≤ km) (t : time+100 ≤ 291)
    (route : 10*km ≤ speed*time) : 239 ≤ speed := by
  have u : time ≤ 191 := by omega
  have h := Nat.mul_le_mul_left speed u
  omega
end RanisClock
