namespace CappedReach

-- The list records transfer counts for reached retrievals only. Unused
-- retrievals have zero transfers. One delivery can mark each reached entry.
theorem allocation (c k t : Nat) (hc : 0 < c) (lo : k ≤ t) (hi : t ≤ k*c) :
    ∃ xs : List Nat, xs.length = k ∧ xs.sum = t ∧
      ∀ x ∈ xs, 1 ≤ x ∧ x ≤ c := by
  induction k generalizing t with
  | zero =>
    simp at hi
    exact ⟨[], rfl, by simp [hi], by simp⟩
  | succ k ih =>
    rw [Nat.succ_mul] at hi
    have hk : k ≤ k*c := Nat.le_mul_of_pos_right k hc
    let x := min c (t-k)
    have hx : 1 ≤ x ∧ x ≤ c := by unfold x; omega
    obtain ⟨xs, len, total, ok⟩ := ih (t-x) (by unfold x; omega) (by unfold x; omega)
    refine ⟨x::xs, by simp [len], ?_, ?_⟩
    · rw [List.sum_cons, total]
      unfold x
      omega
    · intro y hy
      rcases List.mem_cons.mp hy with eq | rest
      · exact eq.symm ▸ hx
      · exact ok y rest

theorem necessary (c : Nat) (xs : List Nat)
    (h : ∀ x ∈ xs, 1 ≤ x ∧ x ≤ c) :
    xs.length ≤ xs.sum ∧ xs.sum ≤ xs.length*c := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have hs := ih (fun y hy => h y (by simp [hy]))
    rw [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

end CappedReach
