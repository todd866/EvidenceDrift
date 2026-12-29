namespace PrintedHazards

-- True HR is m / (200*k). Each displayed HR is in hundredths.
-- A displayed whole percent reduction p permits half a point either way.
def agrees (h p : Nat) : Prop :=
  ∃ m k : Nat, 0 < k ∧ (2*h - 1)*k ≤ m ∧ m ≤ (2*h + 1)*k ∧
    (2*p - 1)*k + m ≤ 200*k ∧ 200*k ≤ (2*p + 1)*k + m

theorem displayedPairs :
    ¬agrees 79 25 ∧ ¬agrees 72 18 ∧ ¬agrees 44 66 := by
  unfold agrees
  refine ⟨?_, ?_, ?_⟩ <;> rintro ⟨m,k,h,a,b,c,d⟩ <;> omega

theorem sourcePairs :
    agrees 75 25 ∧ agrees 79 21 ∧ agrees 72 28 ∧ agrees 44 56 := by
  exact ⟨⟨150,1,by decide⟩,⟨158,1,by decide⟩,
    ⟨144,1,by decide⟩,⟨88,1,by decide⟩⟩

end PrintedHazards
