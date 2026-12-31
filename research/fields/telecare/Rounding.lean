import Std
namespace Rounding
-- QALYs in thousandths. Use only the published arm means to two decimals.
def fits (active wait : Nat) : Prop :=
  155 < active ∧ active < 165 ∧ 145 < wait ∧ wait < 155

-- At 30,000 euros/QALY the incremental value is 30 euros per thousandth.
-- Two active arms can have identical displayed means and share a control.
-- At the midpoint both switch. Near either edge both can instead agree.
theorem possible :
    (fits 156 153 ∧ 30*(156-153) < 147) ∧
    (fits 160 150 ∧ 256 < 30*(160-150) ∧ 30*(160-150) < 405) ∧
    (fits 163 147 ∧ 455 < 30*(163-147)) := by
  unfold fits
  omega

-- If the incremental 0.01 itself is independently rounded to hundredths,
-- even restricting to its interior still does not force a switch.
theorem narrow :
    fits 157 151 ∧ 5 < 157-151 ∧ 157-151 < 15 ∧ 30*(157-151) < 256 ∧
    fits 163 149 ∧ 5 < 163-149 ∧ 163-149 < 15 ∧ 405 < 30*(163-149) := by
  unfold fits
  omega
end Rounding
