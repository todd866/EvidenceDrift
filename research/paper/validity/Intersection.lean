import ClaimTransport

namespace Intersection
open ClaimTransport

-- Deaths in both, ICU only, CAP only and neither, respectively.
structure Cells where
  both : Nat
  icu : Nat
  cap : Nat
  other : Nat

def margins (c : Cells) : Nat × Nat × Nat :=
  (c.both + c.icu + c.cap + c.other, c.both + c.icu, c.both + c.cap)

-- Sharp for the supplied margins, including the integer endpoints.
theorem sharp (n i a x : Nat) :
    (∃ c, margins c = (n,i,a) ∧ c.both = x) ↔
    x ≤ i ∧ x ≤ a ∧ i + a ≤ n + x := by
  constructor
  · rintro ⟨⟨b,u,v,w⟩,h,e⟩
    simp [margins] at h
    simp at e
    omega
  · intro h
    refine ⟨⟨x,i-x,a-x,n+x-(i+a)⟩,?_,rfl⟩
    simp [margins]
    omega

theorem control (x : Nat) :
    (∃ c, margins c = (336,273,206) ∧ c.both = x) ↔ 143 ≤ x ∧ x ≤ 206 := by
  rw [sharp]; omega

theorem guided (x : Nat) :
    (∃ c, margins c = (286,229,175) ∧ c.both = x) ↔ 118 ≤ x ∧ x ≤ 175 := by
  rw [sharp]; omega

-- Constructed equal intersection sizes. Each cell contains enough participants.
def capacity (n c : Cells) : Prop :=
  c.both ≤ n.both ∧ c.icu ≤ n.icu ∧ c.cap ≤ n.cap ∧ c.other ≤ n.other

def ctrlN : Cells := ⟨750,483,718,1421⟩
def pctN : Cells := ⟨750,464,692,1430⟩

theorem sizes : margins ctrlN = (3372,1233,1468) ∧
    margins pctN = (3336,1214,1442) := by decide +revert

theorem feasible (x y : Nat) (hx : 143 ≤ x ∧ x ≤ 206) (hy : 118 ≤ y ∧ y ≤ 175) :
    ∃ c g, margins c = (336,273,206) ∧ margins g = (286,229,175) ∧
    c.both = x ∧ g.both = y ∧ capacity ctrlN c ∧ capacity pctN g := by
  obtain ⟨c,hc,ec⟩ := (control x).mpr hx
  obtain ⟨g,hg,eg⟩ := (guided y).mpr hy
  refine ⟨c,g,hc,hg,ec,eg,?_⟩
  simp [margins] at hc hg
  simp [capacity, ctrlN, pctN]
  omega

def observed (p : Cells × Cells) := (margins p.1, margins p.2)
def fewer (p : Cells × Cells) := p.2.both < p.1.both

theorem sign_lost : ¬ Exact observed fewer := by
  intro h
  obtain ⟨c,g,hc,hg,ec,eg,_⟩ := feasible 160 159 (by decide) (by decide)
  obtain ⟨d,f,hd,hf,ed,ef,_⟩ := feasible 160 161 (by decide) (by decide)
  have same : observed (c,g) = observed (d,f) := by simp [observed,hc,hg,hd,hf]
  have e := (exact_iff _ _).mp h _ _ same
  simp [fewer,ec,eg,ed,ef] at e

end Intersection
