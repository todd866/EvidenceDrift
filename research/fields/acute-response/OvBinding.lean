import Std

namespace OvBinding

variable {Row Person Score Result : Type}

/-- A link assigns exactly one person to each published score row and vice versa. -/
structure Link (Row Person : Type) where
  who : Row → Person
  unique : ∀ i j, who i = who j → i = j
  covers : ∀ p, ∃ i, who i = p

def view (a : Link Row Person) (y : Person → Bool) (s : Row → Score) :=
  fun i => (y (a.who i), s i)

def selected (a : Link Row Person) (s : Row → Score) (flag : Score → Bool)
    (p : Person) : Prop :=
  ∃ i, a.who i = p ∧ flag (s i) = true

/-- The full score tuple stays together. A summary can inspect every outcome
and score, but may not look up the person associated with a row. -/
theorem same_report (a b : Link Row Person) (y : Person → Bool) (s : Row → Score)
    (agree : ∀ i, y (a.who i) = y (b.who i))
    (report : (Row → Bool × Score) → Result) :
    report (view a y s) = report (view b y s) := by
  apply congrArg report
  funext i
  simp [view, agree i]

/-- Even with an auxiliary check, no decoder can recover both decisions
when the check agrees but one person moves across the cutoff. -/
theorem no_decoder {Aux : Type} (a b : Link Row Person) (y : Person → Bool)
    (s : Row → Score) (flag : Score → Bool)
    (agree : ∀ i, y (a.who i) = y (b.who i))
    (aux : Link Row Person → Aux) (same : aux a = aux b)
    (i j : Row) (person : a.who i = b.who j)
    (yes : flag (s i) = true) (no : flag (s j) = false) :
    ¬ ∃ decode : (Row → Bool × Score) → Aux → Person → Prop,
      ∀ c : Link Row Person, ∀ p, decode (view c y s) (aux c) p ↔ selected c s flag p := by
  rintro ⟨decode, correct⟩
  have h := (correct a (a.who i)).mpr ⟨i, rfl, yes⟩
  have hv : view a y s = view b y s := same_report a b y s agree id
  rw [hv, same, person] at h
  obtain ⟨k, hk, pos⟩ := (correct b (b.who j)).mp h
  rw [b.unique k j hk, no] at pos
  contradiction

#print axioms same_report
#print axioms no_decoder
end OvBinding
