-- Threshold bins 1..5 correspond to .01 through .05. Bin 6 is above .05.
def countAt (k f c t l s : Nat) :=
  (if f ≤ k then 1 else 0) + (if c ≤ k then 1 else 0) +
  (if t ≤ k then 1 else 0) + (if l ≤ k then 1 else 0) +
  (if s ≤ k then 1 else 0)

def passes (f c t l s : Nat) :=
  ∃ k : Nat, 1 ≤ k ∧ k ≤ 5 ∧ f ≤ k ∧ k ≤ countAt k f c t l s

theorem sufficient (f c t l s : Nat) (hf : f ≤ 2) (hc : c ≤ 2) :
    passes f c t l s := by
  refine ⟨2, by decide, by decide, hf, ?_⟩
  simp [countAt, hf, hc] <;> try omega

theorem necessary (f c t l s : Nat) (ok : passes f c t l s) :
    f ≤ 2 ∨ t ≤ 3 ∨ l ≤ 5 ∨ s ≤ 5 := by
  obtain ⟨k, _, _, _, h⟩ := ok
  unfold countAt at h
  repeat' first | omega | split at h
