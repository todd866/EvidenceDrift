namespace Oncology

-- Sums of squares in millionths. yTotal is scaled by N.
-- Distances are twice the adjusted gaps in thousandths.
def cert (xWithin yWithin yTotal g12 g13 g23 threshold : Nat) : Prop :=
  4*yTotal < 9*58*xWithin ∧
  threshold*4*58*yWithin <
    27*(19*19*g12^2 + 19*20*g13^2 + 19*20*g23^2)

instance (a b c d e f g : Nat) : Decidable (cert a b c d e f g) := by
  unfold cert
  infer_instance

theorem depression : cert 3733565175 2825620975 274163532275
    1820 19000 15150 9 := by decide +kernel

theorem anxiety : cert 2714789575 1666642375 252013154650
    0 26570 22380 32 := by decide +kernel

-- Any positive residual denominator and extra SS obeying the
-- depression bounds must give F > 9. Inputs scaled by 4*N.
theorem depression_ratio (extra residual : Nat)
    (h : 19*19*1820^2 + 19*20*19000^2 + 19*20*15150^2 ≤ extra)
    (r : residual ≤ 4*58*2825620975) :
    9*residual < 27*extra := by omega
end Oncology
