import Std

namespace SiteOrder

-- A categorical model may attach an arbitrary coefficient to each site.
-- It spans exactly the same prediction vectors after any invertible recoding.
def Fits {Study Site Value : Type} (site : Study → Site) (prediction : Study → Value) :=
  ∃ coef : Site → Value, ∀ i, coef (site i) = prediction i

theorem rename {Study Site Code Value : Type} (site : Study → Site)
    (encode : Site → Code) (decode : Code → Site)
    (left : ∀ s, decode (encode s) = s) (prediction : Study → Value) :
    Fits site prediction ↔ Fits (fun i => encode (site i)) prediction := by
  constructor
  · rintro ⟨coef, h⟩
    refine ⟨fun c => coef (decode c), fun i => ?_⟩
    change coef (decode (encode (site i))) = prediction i
    rw [left, h]
  · rintro ⟨coef, h⟩
    exact ⟨fun s => coef (encode s), h⟩

-- Three illustrative sites with integer scores. Swapping two labels
-- can destroy an exact straight-line fit with intercept and slope.
theorem slopeCounterexample :
    (∃ a b : Int, a + b = 1 ∧ a + 2*b = 2 ∧ a + 3*b = 3) ∧
    ¬ (∃ a b : Int, a + b = 1 ∧ a + 3*b = 2 ∧ a + 2*b = 3) := by
  constructor
  · exact ⟨0,1,by decide⟩
  · rintro ⟨a,b,h⟩
    omega

-- A site with one study cannot separate unrestricted additive site
-- and study contributions. Change both without changing any observation.
theorem singleton {Study Site : Type} [DecidableEq Study] [DecidableEq Site]
    (site : Study → Site) (i : Study) (unique : ∀ j, site j = site i → j = i)
    (effect : Site → Int) (offset : Study → Int) (d : Int) :
    ∃ effect' : Site → Int, ∃ offset' : Study → Int,
    effect' (site i) = effect (site i) + d ∧
    ∀ j, effect' (site j) + offset' j = effect (site j) + offset j := by
  refine ⟨fun s => if s = site i then effect s + d else effect s,
          fun j => if j = i then offset j - d else offset j, by simp, ?_⟩
  intro j
  by_cases h : site j = site i
  · have hj := unique j h
    subst j
    simp
    omega
  · have hj : j ≠ i := fun eq => h (congrArg site eq)
    simp [h,hj]
#print axioms rename
#print axioms slopeCounterexample
#print axioms singleton
end SiteOrder
