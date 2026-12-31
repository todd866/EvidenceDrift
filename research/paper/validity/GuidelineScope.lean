import ClaimTransport
namespace GuidelineScope
open ClaimTransport

-- Assuming nearest whole percent and a denominator of 285.
def compatible (k : Nat) : Prop :=
  79*285 ≤ 200*k ∧ 200*k < 81*285

theorem projection (k : Nat) : compatible k ↔ 113 ≤ k ∧ k ≤ 115 := by
  unfold compatible
  omega

theorem excess (k : Nat) (h : compatible k) :
    170 ≤ 285-k ∧ 285-k ≤ 172 := by
  rw [projection] at h
  omega

-- Two identical pairs of numbers can describe different designs.
inductive Basis where | projected | delivered
  deriving DecidableEq

structure Comparison where
  usual : Nat
  rule : Nat
  basis : Basis

def printed (x : Comparison) := (x.usual, x.rule)
def implemented (x : Comparison) := x.basis = Basis.delivered

theorem modality : ¬ Exact printed implemented := by
  intro h
  let a : Comparison := ⟨126,86,.projected⟩
  let b : Comparison := ⟨126,86,.delivered⟩
  have e := (exact_iff _ _).mp h a b rfl
  simp [implemented,a,b] at e

-- The two summaries share one trial. Equality is on the endpoint-specific
-- extraction key, irrespective of the path used to reach it.
def reached {α β : Type} (routes : List (α × β)) (b : β) :=
  ∃ edge ∈ routes, edge.2 = b

theorem another_route {α β : Type} (routes : List (α × β)) (a : α) (b : β)
    (h : reached routes b) (q : β) :
    reached ((a,b)::routes) q ↔ reached routes q := by
  constructor
  · rintro ⟨e,he,eq⟩
    rcases List.mem_cons.mp he with rfl | hm
    · change b = q at eq
      exact eq ▸ h
    · exact ⟨e,hm,eq⟩
  · rintro ⟨e,he,eq⟩
    exact ⟨e,List.mem_cons_of_mem _ he,eq⟩

end GuidelineScope
