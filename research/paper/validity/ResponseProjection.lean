namespace ResponseProjection

-- Exactly the integer points surviving projection to the margins.
def Fits (n events high h : Nat) : Prop :=
  ∃ l : Nat, h + l = events ∧ h ≤ high ∧ l ≤ n - high

theorem support (n events high h : Nat) (valid : high ≤ n) :
    Fits n events high h ↔ events + high - n ≤ h ∧ h ≤ min events high := by
  unfold Fits
  constructor
  · rintro ⟨l, he, hh, hl⟩
    omega
  · intro bounds
    exact ⟨events - h, by omega, by omega, by omega⟩

-- With fixed margins, a crossing of observed rates is not identified.
-- High and complementary stratum comparisons use positive cross products.
theorem reversal :
    ∃ i j i' j' : Nat,
      Fits 281 102 126 i ∧ Fits 278 101 110 j ∧
      Fits 281 102 126 i' ∧ Fits 278 101 110 j' ∧
      i * 110 > j * 126 ∧ (102-i)*168 < (101-j)*155 ∧
      i' * 110 < j' * 126 ∧ (102-i')*168 > (101-j')*155 := by
  refine ⟨55,42,42,45,?_⟩
  simp only [support _ _ _ _ (by decide : 126 ≤ 281),
             support _ _ _ _ (by decide : 110 ≤ 278)]
  decide

end ResponseProjection
