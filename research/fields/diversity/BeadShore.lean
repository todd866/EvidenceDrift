namespace BeadShore

-- Distances in whole metres. The two triangle bounds constrain
-- differences between distances to the same coast.
theorem shared_bound (a b c r : Nat)
    (ac : a ≤ c + r) (cb : c ≤ b + r) :
    a ≤ b + 2 * r := by omega

-- Compare s shell units per i ivory units with two per twelve at Pataud.
-- The equivalence uses cross-products. Ratios require positive denominators.
theorem exceeds (s i : Nat) : 12 * s > 2 * i ↔ i < 6 * s := by omega

theorem single_bundle (i : Nat) : 12 * 1 = 2 * i ↔ i = 6 := by omega
end BeadShore
