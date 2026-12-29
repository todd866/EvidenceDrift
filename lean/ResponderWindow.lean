namespace ResponderWindow

-- Four cells are overlap, early-only, late-only, neither.
def feasible (n early late both : Int) : Prop :=
  0 ≤ both ∧ 0 ≤ early - both ∧ 0 ≤ late - both ∧ 0 ≤ n - early - late + both

theorem sharp (n a b x : Int) :
    feasible n a b x ↔ max 0 (a+b-n) ≤ x ∧ x ≤ min a b := by
  unfold feasible
  omega

-- Every integer gap in this interval is attained, including both extremes.
theorem persistentGap (d : Int) :
    (∃ x y, feasible 181 56 55 x ∧ feasible 181 39 49 y ∧ d=x-y) ↔
    -39 ≤ d ∧ d ≤ 55 := by
  unfold feasible
  constructor
  · rintro ⟨x,y,h,g,e⟩
    omega
  · intro h
    exact ⟨max 0 d, max 0 (-d), by omega⟩

-- Nonnegative empirical covariance in each arm.
theorem associatedGap (d : Int) :
    (∃ x y, feasible 181 56 55 x ∧ feasible 181 39 49 y ∧
      181*x ≥ 56*55 ∧ 181*y ≥ 39*49 ∧ d=x-y) ↔
    -21 ≤ d ∧ d ≤ 44 := by
  unfold feasible
  constructor
  · rintro ⟨x,y,h,g,e⟩
    omega
  · intro h
    exact ⟨max 18 (d+11), max 11 (18-d), by omega⟩

theorem switches (x y : Int) (h : feasible 181 56 55 x) (g : feasible 181 39 49 y) :
    1 ≤ 111-2*x ∧ 111-2*x ≤ 111 ∧ 10 ≤ 88-2*y ∧ 88-2*y ≤ 88 := by
  unfold feasible at *
  omega

theorem tenPoints (d : Int) : 100*d ≥ 10*181 ↔ d ≥ 19 := by omega

end ResponderWindow
