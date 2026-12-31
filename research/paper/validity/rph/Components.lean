namespace Components

-- Values may be expressed in any common integer unit. The six coordinates
-- are differences from an arm with quarterly visits and facility refills.
structure Effects where
  six : Int
  annual : Int
  refill : Int
  group : Int
  point : Int
  residual : Int

def responses (e : Effects) : List Int :=
  [e.annual + e.refill + e.group,
   e.annual + e.refill + e.group + e.point,
   e.six + e.refill,
   e.refill + e.residual,
   e.annual + e.group, e.annual + e.group]

theorem shift (e : Effects) (k : Int) :
    ∃ f : Effects, responses f = responses e ∧
      f.annual - f.six = e.annual - e.six + k := by
  refine ⟨{e with annual := e.annual + k, group := e.group - k}, ?_⟩
  simp [responses]
  omega

theorem recover (e f : Effects) (h : responses e = responses f) :
    e.refill = f.refill ∧ e.six = f.six := by
  simp [responses] at h
  omega

-- A six-month consultation arm with community delivery at three-month
-- supply observes six + group, using the same facility reference.
theorem bridge (e f : Effects)
    (h : responses e = responses f) (b : e.six + e.group = f.six + f.group) :
    e.annual - e.six = f.annual - f.six := by
  simp [responses] at h
  omega

theorem residual_floor (a b prediction radius : Int)
    (h₁ : a - prediction ≤ radius) (h₂ : prediction - b ≤ radius) :
    a - b ≤ 2 * radius := by omega

end Components
