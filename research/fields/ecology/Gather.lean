import Std
namespace Gather

-- q is relative inclusion in integer percentage points for the
-- remaining records. Both denominators stay positive at zero.
def nearHigher (q : Nat) : Bool :=
  (600+11*q)*(1300+12*q) > (500+3*q)*(2000+23*q)
def farHigher (q : Nat) : Bool :=
  (600+11*q)*(1300+12*q) < (500+3*q)*(2000+23*q)

theorem switch_on_grid : (List.range 101).all (fun q =>
    if q ≤ 35 then farHigher q else nearHigher q) = true := by decide +kernel

-- Move the nine intermediate records onto the near side.
theorem boundary :
    6 * 13 < 5 * 20 ∧ (6+4) * (13-7) > (5-4) * (20+7) ∧
    17 * 25 > 8 * 43 ∧ (17+6) * (25-9) > (8-6) * (43+9) := by decide
end Gather
