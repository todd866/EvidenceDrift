namespace Comparator

-- Integer fixed-point arm means. The first two arms share refill interval,
-- the final two share assessment interval. Community delivery can change.
structure Model where
  baseline : Int
  consultation : Int
  community : Int
  refill : Int
  deliveryChange : Int

def observed (m : Model) : Int × Int × Int :=
  (m.baseline, m.baseline + m.consultation + m.community,
   m.baseline + m.consultation + m.community + m.refill + m.deliveryChange)

theorem arbitrary (a b c x y : Int) :
    ∃ m : Model, observed m = (a,b,c) ∧ m.consultation = x ∧ m.refill = y := by
  refine ⟨⟨a,x,b-a-x,y,c-b-y⟩, ?_, rfl, rfl⟩
  simp [observed]
  omega

theorem matched (m : Model) (a b c : Int) (same : m.deliveryChange = 0)
    (h : observed m = (a,b,c)) : m.refill = c-b := by
  simp [observed] at h
  omega

-- With fixed assigned denominators even the adverse completion stays positive.
theorem interval (x y : Int) (hx : 0 ≤ x) (hy : y ≤ 170) :
    (2729+x)*2896 > (2356+y)*3099 := by omega

end Comparator
