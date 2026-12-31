import Std
namespace InlandFish

-- The two outer periods are on opposite sides of 11 ka. The middle
-- one straddles the boundary. All quantities count recovered pieces.
theorem bounds (middle late young : Nat)
    (lo : 94 ≤ middle) (hi : middle ≤ 95)
    (l : 19 ≤ late) (h : late ≤ 37) (part : young ≤ middle) :
    113 * (15 + middle + late) ≤ 128 * (middle + late) ∧
    19 * (15 + middle + late) ≤ 129 * (young + late) ∧
    147 * (young + late) ≤ 132 * (15 + middle + late) := by omega

-- 63.1%, rounded to the nearest tenth of a percentage point.
theorem noCount (early : Nat)
    (lo : 1261*487 ≤ 2000*early) (hi : 2000*early < 1263*487) :
    False := by omega

theorem addition (extra : Nat) (h : extra ≤ 4) :
    2000*(291+extra) < 1261*491 := by omega
end InlandFish
