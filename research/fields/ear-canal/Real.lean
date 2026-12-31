import Results
open Science

-- Even changing the numerator cannot rescue these percentages.
theorem impossible : ∀ f ∈ [westMale, eastCited],
    (List.range (f.total + 1)).any (fun n => { f with cases := n }.holds) = false := by
  simp only [List.mem_cons, List.not_mem_nil, or_false]
  intro f h
  rcases h with rfl | rfl <;> decide

-- Maximum grade by cranium in S1 Table, in print order within sex.
-- Mark Forbes' Quarry, Guattari and Tabun as coastal per Discussion.
abbrev Grade := Nat × Bool
def male : List Grade := [(1,false),(2,false),(1,false),(1,true),(0,false),(0,false),(3,false),(0,false)]
def female : List Grade := [(0,false),(1,false),(1,false),(2,true)]
def unknownSex : List Grade := [(0,true),(0,false),(0,false),(0,false),(1,false),(2,false),
                                (0,false),(0,false),(1,false),(2,false),(1,false)]
def sample := male ++ female ++ unknownSex
def tally (xs : List Grade) := (xs.countP (·.1 > 0), xs.length)
def shore := tally (sample.filter Prod.snd)

theorem recount :
    tally male = (westMale.cases, westMale.total) ∧
    tally female = (westFemale.cases, westFemale.total) ∧
    tally sample = (westAll.cases, westAll.total) ∧ shore = (2,3) := by decide

-- Grant all coastal positives marine exposure. Other positives had
-- marine exposure on visits or only inland water exposure.
structure History where
  localCases : Nat
  visits : Nat
  fresh : Nat

def exposure : Field History (Nat × Nat) Bool where
  possible h := h.localCases ≤ shore.2
  record h := (h.localCases, h.localCases + h.visits + h.fresh)
  question h := decide (h.localCases + h.visits > h.fresh)

def observed := (shore.1, westAll.cases)

theorem threshold (h : History) (e : exposure.record h = observed) :
    exposure.question h = true ↔ 5 ≤ h.visits := by
  change (h.localCases, h.localCases + h.visits + h.fresh) = (2,13) at e
  simp [exposure] at e ⊢
  omega

theorem verdict : exposure.cannotAnswer observed :=
  ⟨⟨2,4,7⟩, ⟨2,5,6⟩, by change 2 ≤ 3; decide, by change 2 ≤ 3; decide, rfl, rfl, by decide⟩
