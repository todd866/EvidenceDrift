import Std

-- Each pair holds old and new contact coordinates for the same point,
-- expressed in common integer units. Straight travel preserves membership
-- of the set of points within probe radius. Give both lists the same floor.
def firstHit (points : List (Int × Int)) (coord : Int × Int → Int)
    (floor : Int) : Int :=
  points.foldr (fun p best => max (coord p) best) floor

theorem straight_bound (points : List (Int × Int)) (floor shift : Int)
    (hs : 0 ≤ shift)
    (h : ∀ p ∈ points, p.1 ≤ p.2 ∧ p.2 ≤ p.1 + shift) :
    firstHit points Prod.fst floor ≤ firstHit points Prod.snd floor ∧
    firstHit points Prod.snd floor ≤ firstHit points Prod.fst floor + shift := by
  induction points with
  | nil => simp [firstHit]; omega
  | cons p ps ih =>
    have hp := h p (by simp)
    have tail := ih (fun q hq => h q (by simp [hq]))
    simp only [firstHit, List.foldr_cons] at tail ⊢
    omega

theorem oblique_exception (old projected recessed shift threshold : Int)
    (win : threshold < projected) (miss : recessed ≤ threshold) :
    old + shift < projected ∨ recessed < old + shift := by
  omega
