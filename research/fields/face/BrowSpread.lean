namespace BrowSpread

-- In common integer units, a lower plane for every event also bounds
-- the total at the aggregate patch forces. Events can be repeated.
structure Event where
  left : Int
  centre : Int
  right : Int
  gain : Int

theorem plane_bound (a b c : Int) (xs : List Event)
    (h : ∀ x ∈ xs, a*x.left + b*x.centre + c*x.right ≤ x.gain) :
    a*(xs.map Event.left).sum + b*(xs.map Event.centre).sum +
    c*(xs.map Event.right).sum ≤ (xs.map Event.gain).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun y hy => h y (by simp [hy]))
    simp only [List.map_cons, List.sum_cons, Int.mul_add]
    omega

end BrowSpread
