namespace MandebGap

-- A chain of admissible hops cannot leave a set closed under those hops.
inductive Chain {V : Type} (hop : V → V → Prop) (start : V) : V → Prop where
  | here : Chain hop start start
  | step {a b} : Chain hop start a → hop a b → Chain hop start b

theorem cut {V : Type} (hop : V → V → Prop) (side : V → Prop)
    (start finish : V) (inside : side start) (outside : ¬side finish)
    (closed : ∀ a b, side a → hop a b → side b) :
    ¬Chain hop start finish := by
  intro path
  apply outside
  clear outside
  induction path with
  | here => exact inside
  | step _ h ih => exact closed _ _ ih h

end MandebGap
