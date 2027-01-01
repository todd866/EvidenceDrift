-- Each triple holds the two occupied counts for a ray and a flag.
def budget (choose : Bool → Bool) : List (Nat × Nat × Bool) → Nat
  | [] => 0
  | (a,b,f) :: rest => (if choose f then b else a) + budget choose rest

theorem selectivePacking (xs : List (Nat × Nat × Bool))
    (h : ∀ x ∈ xs, x.1 = x.2.1) (choose : Bool → Bool) :
    budget choose xs = budget (fun _ => false) xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    obtain ⟨a,b,f⟩ := x
    have hab : a = b := h (a,b,f) (by simp)
    have tail : ∀ x ∈ xs, x.1 = x.2.1 :=
      fun x hx => h x (List.mem_cons_of_mem _ hx)
    simp [budget, hab, ih tail]
