import Std
namespace Reserves

-- The reference-period target equals the reference-period harvest.
theorem opening (harvest served missed expired stock : Nat)
    (use : harvest = served + expired + stock)
    (target : harvest = served + missed) :
    missed = expired + stock := by omega

-- Late units can only come from the opening store or late production.
theorem twoPeriods (early served gap loss stock late finalUse finalGap need : Nat)
    (use : early = served + loss + stock)
    (target : early = served + gap)
    (later : finalUse ≤ stock + late)
    (required : need = finalUse + finalGap) :
    need + loss ≤ gap + finalGap + late := by omega

-- Six-month policy comparison, measured in 36ths.
theorem timing :
    113160 < 120924 ∧ 69960 + 113160 > 25332 + 120924 ∧
    312708 < 320580 ∧ 134628 + 312708 > 53412 + 320580 := by decide
end Reserves
