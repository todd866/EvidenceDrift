import Std
namespace CoastTrauma

-- Compare people with cranial markers, including or excluding one ambiguous case.
theorem coding :
    (2:Nat) * 71 < 3 * 62 ∧ 3 * 62 < 3 * 71 := by decide

-- b is the unknown male denominator in the comparison series.
theorem men (b : Nat) :
    (2 * b > 2 * 36 ↔ b ≥ 37) ∧ (2 * b > 3 * 36 ↔ b ≥ 55) := by omega

-- Cleared denominators for the sex-stratified middle-phase calculation.
theorem phase :
    (4:Nat) * (29*28*27*26*25*26) < 36*35*34*33*32*35 ∧
    5 * (29*28*27*26*25*26) > 36*35*34*33*32*35 := by decide
end CoastTrauma
