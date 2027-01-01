import Std
namespace BrowField

-- Left list's prefix sums never exceed corresponding right sums plus slack.
def bounded : List Int → List Int → Int → Prop
  | [], [], s => 0 ≤ s
  | x::xs, y::ys, s => 0 ≤ s ∧ bounded xs ys (s+y-x)
  | _, _, _ => False

-- Largest excess of a prefix over its length times c, allowing the empty prefix.
def best : List Int → Int → Int
  | [], _ => 0
  | x::xs, c => max 0 (x-c+best xs c)

theorem compare (xs ys : List Int) (s c : Int) (h : bounded xs ys s) :
    best xs c ≤ s + best ys c := by
  induction xs generalizing ys s with
  | nil =>
    cases ys <;> simp [bounded,best] at *
    exact h
  | cons x xs ih =>
    cases ys with
    | nil => simp [bounded] at h
    | cons y ys =>
      simp only [bounded] at h
      have := ih ys (s+y-x) h.2
      simp only [best]
      omega

def excess : List Int → Int → Int
  | [], _ => 0
  | x::xs, c => max 0 (x-c) + excess xs c

theorem none_above (xs : List Int) (c : Int) (h : ∀ x ∈ xs, x ≤ c) :
    excess xs c = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun z hz => h z (by simp [hz]))
    simp only [excess,ht]
    omega

theorem descending (xs : List Int) (c : Int) (h : xs.Pairwise (· ≥ ·)) :
    best xs c = excess xs c := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    obtain ⟨first,tail⟩ := List.pairwise_cons.mp h
    have nonneg : 0 ≤ best xs c := by cases xs <;> simp [best] <;> omega
    have eq := ih tail
    simp only [best,excess]
    by_cases hc : x ≤ c
    · have := none_above xs c (fun z hz => Int.le_trans (first z hz) hc)
      omega
    · omega

theorem all_cuts (xs ys : List Int) (c : Int) (hx : xs.Pairwise (· ≥ ·))
    (hy : ys.Pairwise (· ≥ ·)) (h : bounded xs ys 0) : excess xs c ≤ excess ys c := by
  rw [← descending xs c hx, ← descending ys c hy]
  simpa using compare xs ys 0 c h

end BrowField
