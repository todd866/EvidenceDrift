import Std
namespace Answer
-- Two possible administration settings. An observed report can depend
-- on how the interview is administered. No unobserved true mood is assumed.
structure Person where
  privateAnswer : Bool
  linkedAnswer : Bool

def responses (group : List Person) (linked : Bool) :=
  group.map fun p => if linked then p.linkedAnswer else p.privateAnswer

-- Any amount of private-only validation leaves every linked list possible
-- unless some relation between settings is independently warranted.
theorem compatible (a b : List Bool) (h : a.length = b.length) :
    ∃ g, responses g false = a ∧ responses g true = b := by
  induction a generalizing b with
  | nil =>
    cases b with
    | nil => exact ⟨[],rfl,rfl⟩
    | cons => simp at h
  | cons x xs ih =>
    cases b with
    | nil => simp at h
    | cons y ys =>
      simp at h
      obtain ⟨g, h₁, h₂⟩ := ih ys h
      exact ⟨⟨x,y⟩ :: g, congrArg (List.cons x) h₁, congrArg (List.cons y) h₂⟩

-- A bounded number of changed answers bounds the shift of the count.
def count (f : Person → Bool) (g : List Person) :=
  (g.filter f).length
theorem bound (g : List Person) :
    count Person.linkedAnswer g ≤ count Person.privateAnswer g +
      count (fun p => p.linkedAnswer != p.privateAnswer) g := by
  induction g with
  | nil => simp [count]
  | cons p ps ih =>
    rcases p with ⟨a,b⟩
    cases a <;> cases b <;> simp [count] at * <;> omega
end Answer
