/- A report can be sufficient for one question and insufficient for another.
   The witness moves between domains only with explicit maps for observations
   and for the question being tested. No physical equivalence is assumed. -/
namespace ClaimTransport

variable {X Y R S A : Type}

def Exact (readout : X → R) (question : X → Prop) : Prop :=
  ∃ answer : R → Prop, ∀ x, answer (readout x) ↔ question x

theorem exact_iff (p : X → R) (q : X → Prop) :
    Exact p q ↔ ∀ x y, p x = p y → (q x ↔ q y) := by
  constructor
  · rintro ⟨f, hf⟩ x y h
    rw [← hf x, ← hf y, h]
  · intro h
    refine ⟨fun r => ∃ x, p x = r ∧ q x, ?_⟩
    intro x
    constructor
    · rintro ⟨y, he, hy⟩
      exact (h y x he).mp hy
    · exact fun hx => ⟨x, rfl, hx⟩

-- A failure in the source transfers if the target preserves both the
-- indistinguishability and the answers. No bijection of state spaces needed.
theorem transport {p : X → R} {q : X → Prop} {s : Y → S} {t : Y → Prop}
    (embed : X → Y) (convert : R → S)
    (obs : ∀ x, s (embed x) = convert (p x))
    (meaning : ∀ x, t (embed x) ↔ q x)
    (bad : ¬ Exact p q) : ¬ Exact s t := by
  rintro ⟨f,hf⟩
  apply bad
  exact ⟨fun r => f (convert r), fun x => by
    change f (convert (p x)) ↔ q x
    rw [← obs x]
    exact (hf _).trans (meaning x)⟩

-- A state can be replaced by its report for an intervention exactly when
-- every hidden distinction remains invisible after that intervention.
theorem intervention (p : X → R) (step : X → A → X) :
    (∀ a x y, p x = p y → p (step x a) = p (step y a)) ↔
    (∀ a r, Exact p (fun x => p (step x a) = r)) := by
  constructor
  · intro h a r
    apply (exact_iff _ _).mpr
    intro x y e
    rw [h a x y e]
  · intro h a x y e
    exact ((exact_iff _ _).mp (h a (p (step y a))) x y e).mpr rfl

-- Synthetic hidden countdown: an event occurs at time n.
def history (h n : Nat) : Nat → Prop := fun i => i < h ∧ n ≤ i

theorem pastEnough (i h : Nat) (hi : i < h) :
    Exact (history h) (fun n => n ≤ i) := by
  exact ⟨fun r => r i, fun n => ⟨fun x => x.2, fun x => ⟨hi,x⟩⟩⟩

theorem futureCollision (h : Nat) :
    history h h = history h (h+1) := by
  funext i
  apply propext
  unfold history
  omega

theorem nextUnknown (h : Nat) :
    ¬ Exact (history h) (fun n => n ≤ h) := by
  intro e
  have := ((exact_iff _ _).mp e h (h+1) (futureCollision h)).mp (Nat.le_refl h)
  omega

-- Translate the timing failure into an allocation question. The same five
-- printed groups can be covered by distinct subjects, or exceed capacity.
def fits (a : Nat × List Nat) : Prop := a.2.sum ≤ a.1

theorem capacityHidden :
    ¬ Exact (fun a : Nat × List Nat => a.2) fits := by
  apply transport (p := history 1) (q := fun n => n ≤ 1)
    (fun n => (if n ≤ 1 then 25 else 20, [5,5,5,5,5]))
    (fun _ => [5,5,5,5,5]) (fun _ => rfl) _ (nextUnknown 1)
  intro n
  simp [fits]
  split <;> omega

-- One extra scalar restores this question for every number of groups.
theorem capacityRestored :
    Exact (fun a : Nat × List Nat => (a.2.sum,a.1)) fits :=
  ⟨fun r => r.1 ≤ r.2, fun _ => Iff.rfl⟩

-- Negative control. A single collision can simulate ANY binary question
-- by choosing the target state after seeing the answer. Such a bridge
-- alone is vacuous evidence for shared physics.
theorem arbitraryBinaryBridge {s : Y → S} {t : Y → Prop}
    (a b : Y) (same : s a = s b) (yes : t a) (no : ¬ t b)
    (p : X → R) (q : X → Prop) :
    ∃ e : X → Y, ∃ c : R → S,
      (∀ x, s (e x) = c (p x)) ∧ (∀ x, t (e x) ↔ q x) := by
  classical
  refine ⟨fun x => if q x then a else b, fun _ => s b, ?_, ?_⟩
  · intro x
    by_cases h : q x <;> simp [h, same]
  · intro x
    by_cases h : q x <;> simp [h, yes, no]

-- Stronger certificate: an action map must work before the outcome is
-- chosen. Verify a single step; every finite intervention sequence follows.
def run (step : X → A → X) (x : X) (actions : List A) : X :=
  actions.foldl step x

theorem allProtocols {B : Type} (step : X → A → X) (next : Y → B → Y)
    (e : X → Y) (c : R → S) (u : A → B) (p : X → R) (s : Y → S)
    (obs : ∀ x, s (e x) = c (p x))
    (commute : ∀ x a, e (step x a) = next (e x) (u a))
    (x : X) (protocol : List A) :
    s (run next (e x) (protocol.map u)) = c (p (run step x protocol)) := by
  induction protocol generalizing x with
  | nil => exact obs x
  | cons a rest ih =>
    change s (run next (next (e x) (u a)) (rest.map u)) =
      c (p (run step (step x a) rest))
    rw [← commute]
    exact ih _

-- Subject allocation and resource balance. Each request is for fresh
-- subjects. Negative balance records an infeasible request, not actual use.
abbrev Plan := Nat × List Nat
def addArm (x : Plan) (n : Nat) : Plan := (x.1, n :: x.2)
def reserve (x : Plan) : Int := (x.1 : Int) - (x.2.sum : Int)
def debit (z : Int) (n : Nat) : Int := z - (n : Int)

theorem reserveForecast (x : Plan) (requests : List Nat) :
    run debit (reserve x) requests = reserve (run addArm x requests) := by
  have step : ∀ y n, reserve (addArm y n) = debit (reserve y) n := by
    intro y n
    simp [reserve, addArm, debit]
    omega
  have h := allProtocols addArm debit reserve id id reserve id
    (fun _ => rfl) step x requests
  simpa using h

-- Whether a plan fits today is too coarse even for one more subject.
def now (x : Plan) : Bool := decide (0 ≤ reserve x)
theorem presentFails :
    ¬ Exact now (fun x => now (addArm x 1)) := by
  intro h
  have same : now (25,[5,5,5,5,5]) = now (26,[5,5,5,5,5]) := by
    simp [now, reserve]
  have z := (exact_iff _ _).mp h _ _ same
  simp [now, reserve, addArm] at z

#print axioms reserveForecast
#print axioms presentFails
#print axioms arbitraryBinaryBridge
#print axioms allProtocols
#print axioms capacityHidden
#print axioms intervention
end ClaimTransport
