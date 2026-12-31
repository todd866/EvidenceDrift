namespace Support

inductive Endpoint where
  | mortality | scanUse | dose
  deriving DecidableEq

inductive Finding where
  | noComparison | inconclusive | lower | higher
  deriving DecidableEq

abbrev Study := Endpoint → Finding
def Direct (studies : List Study) (e : Endpoint) :=
  ∃ s ∈ studies, s e = .lower

-- A conjunction can draw on different studies. Each component still
-- requires a supporting contrast for the specified centre types.
def Covers (studies : List Study) (claim : List Endpoint) :=
  ∀ e ∈ claim, Direct studies e

theorem missing (ss : List Study) (claim : List Endpoint) (e : Endpoint)
    (included : e ∈ claim) (gap : ∀ s ∈ ss, s e ≠ .lower) :
    ¬ Covers ss claim := by
  intro h
  obtain ⟨s,hs,he⟩ := h e included
  exact gap s hs he

-- Reader-coded from PMID 32724859 and 26778841. NoComparison means
-- no direct comparison for this question in the reviewed material.
def singleSite : Study := fun _ => .noComparison
def centers : Study
  | .mortality => .inconclusive
  | .scanUse => .lower
  | .dose => .noComparison

theorem imaging : Direct [singleSite,centers] .scanUse :=
  ⟨centers,by simp,rfl⟩

-- Even substituting the measured proxy leaves a survival gap.
theorem survival_gap :
    ¬ Covers [singleSite,centers] [.mortality,.scanUse] := by
  apply missing _ _ .mortality (by simp)
  simp [singleSite, centers]

-- Appending more studies of the wrong endpoint cannot fill the gap.
theorem propagate (xs ys : List Study) (e : Endpoint)
    (h : ¬ Direct xs e) (k : ¬ Direct ys e) : ¬ Direct (xs ++ ys) e := by
  rintro ⟨s,hs,he⟩
  rcases List.mem_append.mp hs with l | r
  · exact h ⟨s,l,he⟩
  · exact k ⟨s,r,he⟩
end Support
