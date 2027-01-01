import Std
-- Conservative outward rounding of the measured endpoints, in years BP.
theorem aghar_delay (shell deposit cover : Nat)
    (s : shell ≤ 40240) (c : 39020 ≤ cover)
    (order : cover ≤ deposit) : shell - deposit ≤ 1220 := by omega

-- At half width even outward rounding leaves a gap.
theorem aghar_half (shell deposit cover : Nat)
    (s : shell ≤ 40000) (c : 42250 ≤ cover)
    (order : cover ≤ deposit) : shell < deposit := by omega

-- Even with the younger C20 result, C19 predates any joint collection.
theorem aghar_shared (c19 c24 collection : Nat)
    (a : c19 ≥ 41400) (b : c24 ≤ 40240) (h : collection ≤ c24) :
    1160 ≤ c19 - collection := by omega
