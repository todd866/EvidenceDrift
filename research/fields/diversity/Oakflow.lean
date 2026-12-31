import Std
namespace Oakflow

-- Sum exceedance counts over equally likely outcomes. Each of ten
-- comparisons may cross the 5% threshold in at most one outcome in 20.
theorem count_tail (space hits heavy : Nat)
    (budget : 20*hits ≤ 10*space) (cost : 8*heavy ≤ hits) :
    16*heavy ≤ space := by omega

theorem attained : 36*20 = 720 ∧ 45*16 = 720 ∧ 8*45 = 10*36 := by decide

-- Workbook F4 sums in units of 10^-6, multiplied by two for rounding.
theorem affinity (signal error : Nat)
    (lo : 2*15888-9 ≤ signal) (hi : error ≤ 2*4049+9) :
    39*error < 10*signal := by omega

theorem holm_boundary : 12*4198743 > 50000000 ∧ 13*577900 < 50000000 := by decide
end Oakflow
