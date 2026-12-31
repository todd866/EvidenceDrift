namespace ComponentPath
variable {N : Type} (R : N → N → Prop) (s : N)

inductive Chain : N → Prop where
  | start : Chain s
  | step {x y} : Chain x → R x y → Chain y
  | back {x y} : Chain x → R y x → Chain y

def Fixed (t : N) : Prop :=
  ∀ f g : N → Int, (∀ x y, R x y → f y - f x = g y - g x) →
    f t - f s = g t - g s

theorem identified (t : N) : Fixed R s t ↔ Chain R s t := by
  classical
  constructor
  · intro h
    let g : N → Int := fun x => if Chain R s x then 1 else 0
    have same : ∀ x y, R x y → (0:Int) - 0 = g y - g x := by
      intro x y e
      have eq : Chain R s x ↔ Chain R s y :=
        ⟨fun p => .step p e, fun p => .back p e⟩
      simp [g, eq]
    have a := h (fun _ => 0) g same
    apply Classical.byContradiction
    intro hn
    simp [g, hn, Chain.start] at a
  · intro p f g h
    induction p with
    | start => simp
    | step _ e ih => have := h _ _ e; omega
    | back _ e ih => have := h _ _ e; omega
end ComponentPath
