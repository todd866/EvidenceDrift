namespace ClinicPath

-- k retrievals each contribute a first transfer. Further transfers are
-- unrestricted and may all be assigned to one of those k retrievals.
def Possible (actual transfers k : Nat) : Prop :=
  0 < k ∧ ∃ unused repeatCount : Nat,
    actual = k + unused ∧ transfers = k + repeatCount

theorem exact_range (a t k : Nat) :
    Possible a t k ↔ 0 < k ∧ k ≤ min a t := by
  constructor
  · rintro ⟨pos, u, r, ha, ht⟩
    omega
  · rintro ⟨pos, bound⟩
    exact ⟨pos, a-k, t-k, by omega, by omega⟩

-- For positive counts, every feasible first-clinic reach fraction exceeds
-- every second-clinic fraction iff its minimum exceeds the other's maximum.
theorem forced (a t b u : Nat) (ha : 0 < a) (ht : 0 < t)
    (hb : 0 < b) (hu : 0 < u) :
    (∀ k l, Possible a t k → Possible b u l → k*b > l*a) ↔
    b > min b u * a := by
  constructor
  · intro h
    have z := h 1 (min b u) ((exact_range ..).mpr (by omega))
      ((exact_range ..).mpr (by omega))
    simpa using z
  · intro gap k l hk hl
    obtain ⟨pos, _⟩ := (exact_range ..).mp hk
    obtain ⟨_, upper⟩ := (exact_range ..).mp hl
    have left := Nat.mul_le_mul_right b (show 1 ≤ k by omega)
    have right := Nat.mul_le_mul_right a upper
    omega

end ClinicPath
