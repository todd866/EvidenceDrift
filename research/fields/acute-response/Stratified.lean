namespace Stratified
-- For 6.765 <= q <= 6.775, sqrt(2q/pi) exceeds 1.8 using pi < 4.
-- exp(-q/2) >= (1 - 6.775/256)^128 by exp(x) >= 1+x.
-- Certify the rational arithmetic only, conditional on the tail bound.
def lower : Rat := (18/10 : Rat) * (1 - (6775/256000 : Rat))^128
theorem prefactor : (18/10 : Rat)^2 < 2*(6765/1000)/4 := by decide +kernel
theorem lower_bound : (5/100 : Rat) < lower := by decide +kernel
end Stratified
