import Std

/- Same people, same binary symptom definition, two complete observations.
   A transition to zero reported symptoms need not mean sustained recovery.
   Comparisons of separate study pools are outside these assumptions. -/

namespace PrevalenceFlow

structure Table (n before after both cleared appeared neither : Nat) : Prop where
  first  : both + cleared = before
  second : both + appeared = after
  total  : both + cleared + appeared + neither = n

def Feasible (n before after cleared : Nat) : Prop :=
  ∃ both appeared neither, Table n before after both cleared appeared neither

theorem net_change {n a b s r j w : Nat} (h : Table n a b s r j w) :
    a + j = b + r := by
  have := h.first
  have := h.second
  omega

/-- Every integer in the bounds has an explicit four-cell witness. -/
theorem feasible_iff (n a b r : Nat) (ha : a ≤ n) (hb : b ≤ n) :
    Feasible n a b r ↔ a - b ≤ r ∧ r ≤ min a (n - b) := by
  constructor
  · rintro ⟨s, j, w, h⟩
    have h1 := h.first
    have h2 := h.second
    have h3 := h.total
    omega
  · intro h
    exact ⟨a - r, b + r - a, n - b - r, ⟨by omega, by omega, by omega⟩⟩

theorem interior_ambiguous (n a b : Nat)
    (ha : 0 < a) (ha' : a < n) (hb : 0 < b) (hb' : b < n) :
    ∃ r₁ r₂, r₁ < r₂ ∧ Feasible n a b r₁ ∧ Feasible n a b r₂ := by
  refine ⟨a - b, min a (n - b), by omega, ?_, ?_⟩
  · apply (feasible_iff n a b _ (by omega) (by omega)).2
    omega
  · apply (feasible_iff n a b _ (by omega) (by omega)).2
    omega

-- Hypothetical common cohort. No data are imputed to the meta-analyses.
theorem hypothetical_range (r : Nat) :
    Feasible 100 42 20 r ↔ 22 ≤ r ∧ r ≤ 42 := by
  exact feasible_iff 100 42 20 r (by decide) (by decide)

-- The next two checks are conditional on the transcribed counts, PMC11331845 Table 2.
theorem observed_cells : Table 1594 289 182 70 219 112 1193 :=
  ⟨rfl, rfl, rfl⟩

theorem margins_alone (r : Nat) :
    Feasible 1594 289 182 r ↔ 107 ≤ r ∧ r ≤ 289 := by
  exact feasible_iff 1594 289 182 r (by decide) (by decide)

end PrevalenceFlow
