-- Common nonnegative weights on matched runs. Entries in units of 1e-8.
-- Each pair allows a last-place rounding error on either side.
def weighted (rows : List (Nat × Nat × Nat)) : Nat × Nat :=
  match rows with
  | [] => (0,0)
  | (a,b,w)::xs => (w*a + (weighted xs).1, w*b + (weighted xs).2)

theorem weighted_seven (rows : List (Nat × Nat × Nat))
    (bounds : ∀ r ∈ rows, 107*r.1 ≤ 100*r.2.1) :
    107*(weighted rows).1 ≤ 100*(weighted rows).2 := by
  induction rows with
  | nil => simp [weighted]
  | cons r rs ih =>
    obtain ⟨a,b,w⟩ := r
    have h := Nat.mul_le_mul_right w (bounds (a,b,w) (by simp))
    have tail := ih (fun r hr => bounds r (by simp [hr]))
    simp only [weighted, Nat.mul_add]
    apply Nat.add_le_add _ tail
    simpa [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using h

-- Main Halle reconstruction, central site, three widths by three angles.
example : ([(1569074,1811361),(1672377,1995624),(1548531,1675158),
            (1597917,1851745),(1713750,2025796),(1605902,1728225),
            (1617029,1873040),(1726626,2003289),(1646896,1777334)] :
           List (Nat × Nat)).all (fun p => 107*(p.1+1) ≤ 100*(p.2-1)) = true := by decide
