namespace HubTools

-- At 25 years per generation, travelling at most 50 km net per
-- generation for 45,000 - 44,415 years cannot span even 4,067 km.
theorem lateStart (distance duration : Nat)
    (d : 4067 ≤ distance) (t : duration ≤ 585) :
    50 * duration < 25 * distance := by omega

-- A distance rule that accepts the closest age-compatible IUP
-- comparison must also accept the nearer UP comparison at Oase.
theorem both (limit : Nat) (iup : 6088 ≤ limit) : 470 ≤ limit := by omega

end HubTools
