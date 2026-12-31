namespace Grammar

-- Encoding an interpretation back in the same private convention.
theorem echo {M S : Type} (p q : M → S) (s t : S → M)
    (hs : ∀ m, s (p m) = m) (ht : ∀ m, t (q m) = m) :
    (fun m => s (p m)) = (fun m => t (q m)) := by
  funext m
  rw [hs,ht]

theorem hidden_swap :
    ∃ m : Nat × Nat, m ≠ m.swap ∧ m = m.swap.swap := by
  exact ⟨(5000,8000),by decide⟩

-- Each elicited answer selects a slot. Two parsers are different if
-- they select different slots for at least one semantic question.
def identifies {Slot Role Value : Type} (signature : Slot → Value) :=
  ∀ f g : Role → Slot, (∀ r, signature (f r) = signature (g r)) → f = g

theorem criterion {Slot Role Value : Type} (r : Role) (s : Slot → Value) :
    identifies (Role := Role) s ↔ ∀ a b, s a = s b → a = b := by
  constructor
  · intro h a b e
    exact congrFun (h (fun _ => a) (fun _ => b) (fun _ => e)) r
  · intro h f g e
    exact funext (fun i => h _ _ (e i))

inductive Slot where | observation | plan | request
  deriving DecidableEq
open Slot
abbrev Trial := Slot → Bool

def diff (a b : Bool) : Nat := if a = b then 0 else 1

def distance (xs : List Trial) (a b : Slot) : Nat :=
  (xs.map fun t => diff (t a) (t b)).sum

-- Each binary exercise separates at most two of the three pairs.
theorem budget (xs : List Trial) :
    distance xs observation plan + distance xs observation request +
    distance xs plan request ≤ 2 * xs.length := by
  induction xs with
  | nil => decide
  | cons t ts ih =>
    have step : ∀ x y z, diff x y + diff x z + diff y z ≤ 2 := by decide
    have h := step (t observation) (t plan) (t request)
    simp only [distance,List.map_cons,List.sum_cons,List.length_cons] at *
    omega

def separated (xs : List Trial) (k : Nat) :=
  ∀ a b, a ≠ b → k ≤ distance xs a b

theorem minimum (xs : List Trial) (k : Nat) (h : separated xs k) :
    3 * k ≤ 2 * xs.length := by
  have p := h observation plan (by decide)
  have q := h observation request (by decide)
  have r := h plan request (by decide)
  have s := budget xs
  omega

def oddOne (a : Slot) : Trial := fun b => decide (a = b)
def clean := [oddOne plan, oddOne request]
def robust := [oddOne observation, oddOne plan, oddOne plan,
               oddOne request, oddOne request]

theorem two : separated clean 1 := by
  intro a b
  cases a <;> cases b <;> decide

theorem five : separated robust 3 := by
  intro a b
  cases a <;> cases b <;> decide

-- Keep each answer separately, including repeated trials.
def errors (log : List (Trial × Bool)) (a : Slot) :=
  (log.map fun item => diff (item.1 a) item.2).sum

theorem triangle (log : List (Trial × Bool)) (a b : Slot) :
    distance (log.map Prod.fst) a b ≤ errors log a + errors log b := by
  induction log with
  | nil => simp [distance, errors]
  | cons item tail ih =>
    have step : ∀ x y z, diff x y ≤ diff x z + diff y z := by decide
    have h := step (item.1 a) (item.1 b) item.2
    simp only [distance,errors,List.map_cons,List.sum_cons] at *
    omega

theorem unique (log : List (Trial × Bool)) (e : Nat)
    (h : separated (log.map Prod.fst) (2*e+1)) (a b : Slot)
    (ha : errors log a ≤ e) (hb : errors log b ≤ e) : a = b := by
  by_cases eq : a = b
  · exact eq
  · have low := h a b eq
    have high := triangle log a b
    omega
end Grammar
