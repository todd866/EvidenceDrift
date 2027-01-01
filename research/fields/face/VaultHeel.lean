namespace VaultHeel

-- Even if the one missing near lead fails and both missing distant
-- leads pass, the near fraction exceeds the distant fraction.
theorem proximity (a b : Nat) (hb : b ≤ 2) :
    (7 + a) * 19 > (4 + b) * 11 := by omega

-- Missing heel results cannot reverse this sample ordering either.
theorem replication (m : Nat) :
    4 * 16 < (7 + m) * 14 := by omega

end VaultHeel
