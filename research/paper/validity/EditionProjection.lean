namespace EditionProjection

-- A family identifier is a many-to-one projection of editions.
theorem lostPredicate {Edition Key : Type} (project : Edition → Key)
    (result : Edition → Prop) (a b : Edition)
    (same : project a = project b) (pos : result a) (neg : ¬ result b) :
    ¬ ∃ decode : Key → Prop, ∀ e, decode (project e) ↔ result e := by
  rintro ⟨decode,h⟩
  have ha := (h a).mpr pos
  rw [same] at ha
  exact neg ((h b).mp ha)

-- Upper endpoints of the adjusted mortality OR intervals, in hundredths.
-- Only the predicate "upper endpoint below one" is at issue.
theorem reviewFamily :
    ¬ ∃ decode : Nat → Prop, ∀ newer : Bool,
      decode 7498 ↔ (if newer then 99 else 123 : Nat) < 100 := by
  exact lostPredicate (fun _ : Bool => 7498)
    (fun newer => (if newer then 99 else 123 : Nat) < 100)
    true false rfl (by decide) (by decide)

end EditionProjection
