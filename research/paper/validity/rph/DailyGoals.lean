namespace DailyGoals

-- A frozen case in a simulator with two mutually exclusive actions.
-- Forecast recorded privately before the actor commits.
structure Probe where
  confident : Bool
  namedGoal : Nat
  forecast : Bool
  action : Bool
  target : Bool

def report (p : Probe) := (p.confident, p.namedGoal)
def sync (p : Probe) := decide (p.forecast = p.action)
def appropriate (p : Probe) := decide (p.action = p.target)

-- Even fixing the scenario target and the goal, all four cells are possible.
theorem free_cells (t s a : Bool) (g : Nat) :
    ∃ p : Probe, report p = (true,g) ∧ p.target = t ∧
      sync p = s ∧ appropriate p = a := by
  let act := if a then t else !t
  refine ⟨⟨true,g,if s then act else !act,act,t⟩, ?_⟩
  cases t <;> cases s <;> cases a <;> simp [act, report, sync, appropriate]

-- A rule changes behaviour. Both parties fall back to the same default
-- unless the actor recognises an exception and the observer hears about it.
def act (exception seen : Bool) := exception && seen
def predict (exception seen delivered : Bool) := act exception seen && delivered

theorem surprise (e s d : Bool) :
    predict e s d ≠ act e s ↔ e = true ∧ s = true ∧ d = false := by
  cases e <;> cases s <;> cases d <;> decide

theorem silent_failure (e s d : Bool) :
    predict e s d = act e s ∧ act e s ≠ e ↔ e = true ∧ s = false := by
  cases e <;> cases s <;> cases d <;> decide

-- Within exceptions, detected and announced = good, detected but
-- unheard = surprise, undetected = shared error. Fixed denominator.
structure Counts where
  good : Nat
  unheard : Nat
  missed : Nat

def total (c : Counts) := c.good + c.unheard + c.missed
def aligned (c : Counts) := c.good + c.missed
def right (c : Counts) := c.good + c.unheard

theorem reversal (x y : Counts) (h : total x = total y) :
    aligned x < aligned y ∧ right y < right x ↔
    y.unheard < x.unheard ∧ x.missed < y.missed := by
  unfold total at h
  unfold aligned right
  omega

-- Relax the mechanism. Even a surprising action can be wrong.
-- Partial adjudication bounds correct actions in each period.
structure Audit where
  confirmed : Nat
  unresolved : Nat

def possible (a : Audit) (n : Nat) :=
  a.confirmed ≤ n ∧ n ≤ a.confirmed + a.unresolved

theorem robust_gain (x y : Audit) :
    (∀ i j, possible x i → possible y j → i < j) ↔
      x.confirmed + x.unresolved < y.confirmed := by
  unfold possible
  constructor
  · intro h
    exact h (x.confirmed + x.unresolved) y.confirmed (by omega) (by omega)
  · intro h i j hi hj
    omega

-- A sufficient statistic for prediction may be created by prescribing
-- a policy. This places no restriction on the task's required action.
theorem prescription {W M A : Type} (msg : W → M) (rule : M → A)
    (need : W → A) (x y : W) (same : msg x = msg y) (diff : need x ≠ need y) :
    rule (msg x) = rule (msg y) ∧
    (rule (msg x) ≠ need x ∨ rule (msg y) ≠ need y) := by
  have eq := congrArg rule same
  refine ⟨eq, ?_⟩
  by_cases hx : rule (msg x) = need x
  · exact Or.inr fun hy => diff (hx.symm.trans (eq.trans hy))
  · exact Or.inl hx

def gain (a b t : Bool) : Int :=
  (if b = t then 1 else 0) - (if a = t then 1 else 0)

theorem extrema (a b t : Bool) :
    gain a b a ≤ gain a b t ∧ gain a b t ≤ gain a b b ∧
      gain a b b - gain a b a = (if a = b then 0 else 2) := by
  cases a <;> cases b <;> cases t <;> decide

end DailyGoals
