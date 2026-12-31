-- Conditional on Table 1 categorical counts in Montoya et al. (2016).
-- RDQ rows at baseline and columns at six months, ordered yes/no/missing.
namespace RdqPersistence
structure Grid where
  yy : Nat
  yn : Nat
  ym : Nat
  ny : Nat
  nn : Nat
  nm : Nat
  my : Nat
  mn : Nat
  mm : Nat

def margins (t : Grid) :=
  (t.yy+t.yn+t.ym, t.ny+t.nn+t.nm, t.my+t.mn+t.mm,
   t.yy+t.ny+t.my, t.yn+t.nn+t.mn, t.ym+t.nm+t.mm)

def fits (a b : Grid) : Prop :=
  margins a = (396,121,4,462,50,9) ∧ margins b = (42,12,0,9,44,1)

def fixed (a b : Grid) : Prop :=
  (a.ym,a.nm,a.my,a.mn,a.mm) = (9,0,4,0,0) ∧
  (b.ym,b.nm,b.my,b.mn,b.mm) = (1,0,0,0,0)

theorem bounds (a b : Grid) (h : fits a b) :
    2 ≤ a.nn+b.nn ∧ a.nn+b.nn ≤ 62 := by
  simp [fits, margins] at h
  omega

-- The entire interval 3..62 survives even with all missing cells fixed.
theorem construct (k : Nat) (l : 3 ≤ k) (u : k ≤ 62) :
    ∃ a b, fits a b ∧ fixed a b ∧ a.nn+b.nn = k := by
  let x := min 50 (k-3)
  let y := k-x
  refine ⟨⟨337+x,50-x,9,121-x,x,0,4,0,0⟩,
          ⟨y-3,44-y,1,12-y,y,0,0,0,0⟩, ?_⟩
  simp [fits, margins, fixed, y, x]
  all_goals omega

theorem sharp (k : Nat) :
    (∃ a b, fits a b ∧ a.nn+b.nn = k) ↔ 2 ≤ k ∧ k ≤ 62 := by
  constructor
  · rintro ⟨a,b,h,rfl⟩
    exact bounds a b h
  · rintro ⟨l,u⟩
    by_cases h : k = 2
    · subst k
      exact ⟨⟨337,50,9,121,0,0,4,0,0⟩,⟨0,42,0,9,2,1,0,0,0⟩,⟨rfl,rfl⟩,rfl⟩
    · obtain ⟨a,b,hf,_,e⟩ := construct k (by omega) u
      exact ⟨a,b,hf,e⟩

theorem completePairs (a b : Grid) (h : fits a b) (f : fixed a b) :
    a.yy+a.yn+b.yy+b.yn = 428 ∧ a.ny+a.nn+b.ny+b.nn = 133 ∧
    a.yn+b.yn+a.nn+b.nn = 94 ∧ 3 ≤ a.nn+b.nn := by
  simp [fits,margins] at h
  simp [fixed] at f
  omega

-- Same available complete-pair denominators. Neither direction is identified.
theorem opposite :
    ∃ a b c d, fits a b ∧ fits c d ∧ fixed a b ∧ fixed c d ∧
      (a.nn+b.nn)*428 < (a.yn+b.yn)*133 ∧
      (c.nn+d.nn)*428 > (c.yn+d.yn)*133 := by
  obtain ⟨a,b,h,f,e⟩ := construct 3 (by decide) (by decide)
  obtain ⟨c,d,j,g,i⟩ := construct 62 (by decide) (by decide)
  refine ⟨a,b,c,d,h,j,f,g,?_⟩
  simp [fits,margins] at h j
  simp [fixed] at f g
  omega

-- A common integer prediction for these indistinguishable summaries.
theorem minimax (guess : Nat) :
    ∃ a b, fits a b ∧ fixed a b ∧
      (guess+30 ≤ a.nn+b.nn ∨ a.nn+b.nn+30 ≤ guess) := by
  obtain ⟨a,b,h,f,e⟩ := construct (if guess ≤ 32 then 62 else 3)
    (by split <;> decide) (by split <;> decide)
  exact ⟨a,b,h,f,by split at e <;> omega⟩
-- The constant 32 attains the worst-case guarantee on all feasible tables.
theorem attainable (a b : Grid) (h : fits a b) :
    32 ≤ a.nn+b.nn+30 ∧ a.nn+b.nn ≤ 32+30 := by
  have := bounds a b h
  omega
end RdqPersistence

#print axioms RdqPersistence.sharp
#print axioms RdqPersistence.completePairs
#print axioms RdqPersistence.opposite
#print axioms RdqPersistence.minimax
#print axioms RdqPersistence.attainable

namespace RdqPersistence
-- Compare baseline alerts to no alerts and universal alerts.
-- Price a missed future HAMD nonremission at m, false alarm at f.
theorem baselineDominated (m f : Nat) :
    54*m ≤ 42*m + 121*f ∨ 517*f ≤ 42*m + 121*f := by omega

theorem concurrent (m f : Nat) :
    (9*m + 50*f < 53*m ∧ 9*m + 50*f < 512*f) ↔
    (50*f < 44*m ∧ 9*m < 462*f) := by omega
end RdqPersistence
