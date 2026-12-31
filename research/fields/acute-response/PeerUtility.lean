import Std
namespace PeerUtility
-- d4,d18 are missing programme utility decrements in hundredths.
-- Multiply the monetary contrast by 42*221 to clear utility weights.
def margin (d4 d18 : Int) : Int :=
  481*42*221 - 200*(27*48*d4 + 8*99*d18)
theorem threshold (d : Int) : 0 < margin d d ↔ d ≤ 10 := by
  unfold margin
  omega
theorem later : margin 10 0 > 0 ∧ margin 10 11 > 0 ∧ margin 10 13 < 0 := by
  unfold margin
  decide
-- Health in ten-thousandths of a QALY, savings in tenths of a pound.
-- At £13,000 one unit of health equals 13 tenths of a pound.
theorem rounding (h s : Int) (hlo : 25 ≤ h) (hhi : h ≤ 35)
    (slo : 20655 ≤ s) (shi : s ≤ 20665) :
    1550*13 < 13*h+s ∧ 13*h+s < 1650*13 := by omega
end PeerUtility
