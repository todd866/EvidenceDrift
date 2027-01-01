namespace Skhul
-- All costs in abstract integer units. A trip from Q to S and on to
-- S's cheapest shore is one way to choose a common destination.
theorem shared_cost (q s common link : Int)
    (individual_minima : q + s ≤ common)
    (via_s : common ≤ link + s + s) :
    0 ≤ common - (q+s) ∧ common - (q+s) ≤ link + s - q := by omega

-- Making the destination more specific can shrink the detour when
-- it adds more to Q's direct trip than to S's coastal trip.
theorem target (q s q' s' link : Int) :
    link + s' - q' ≤ link + s - q ↔ s' - s ≤ q' - q := by omega
end Skhul
