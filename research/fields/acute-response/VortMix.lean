namespace VortMix

-- Equal target mixture in both arms. Compare exact risks by clearing
-- denominators. k of 100 start with ideation, the rest with neither category.
def score (k x n y m : Nat) := (100-k)*x*m + k*y*n
def active (k : Nat) := score k 111 1638 184 280 * (1019*176)
def control (k : Nat) := score k 99 1019 104 176 * (1638*280)

theorem crossing (k : Nat) (hk : k ≤ 100) :
    (active k < control k ↔ k ≤ 30) ∧ (control k < active k ↔ 31 ≤ k) := by
  unfold active control score
  omega

theorem differentOrigins : 1 + 1 + 0 + 0 = 2 ∧ 0 + 1 + 0 + 0 = 1 := by decide
end VortMix
