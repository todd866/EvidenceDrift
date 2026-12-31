/- Observing a policy can leave how it was learned undetermined. -/
namespace Learning

-- A trainee can agree because she copies her teacher or because both
-- draw on a common background. The common policy can be constant.
def follows {X : Type} (_context teacher : X → Bool) : X → Bool := teacher
def shared {X : Type} (context _teacher : X → Bool) : X → Bool := context

theorem noIdentification {X : Type} (x : X) (c : X → Bool) :
    follows c c = shared c c ∧
    follows c (fun a => !(c a)) x ≠ shared c (fun a => !(c a)) x := by
  constructor
  · rfl
  · simp only [follows, shared]
    cases c x <;> decide

theorem noDecoder {X : Type} (x : X) (c : X → Bool) :
    ¬ ∃ g : (X → Bool) → (X → Bool) → Bool, ∀ f ∈ [follows, shared],
      g c (f c c) = f c (fun a => !(c a)) x := by
  rintro ⟨g, h⟩
  have a := h follows (by simp)
  have b := h shared (by simp)
  exact (noIdentification x c).2 (a.symm.trans b)

-- Within the higher app recommendations each cell splits by model
-- positive vs clinician alone. Order is severe then other routed high,
-- followed by severe then other routed low.
structure Cells where
  mh : Nat
  mo : Nat
  ml : Nat
  mr : Nat
  jh : Nat
  jo : Nat
  jl : Nat
  jr : Nat

def Fits (t : Cells) : Prop :=
  t.mh + t.jh = 51 ∧ t.mo + t.jo = 168 ∧
  t.ml + t.jl = 9 ∧ t.mr + t.jr = 208 ∧
  t.mh + t.mo + t.ml + t.mr = 415

def extra (t : Cells) := t.jh + t.jl

theorem sharpRange (k : Nat) : (∃ t, Fits t ∧ extra t = k) ↔ k ≤ 21 := by
  constructor
  · rintro ⟨t, ht, he⟩
    unfold Fits at ht
    unfold extra at he
    omega
  · intro hk
    refine ⟨⟨51-k, 147+k, 9, 208, k, 21-k, 0, 0⟩, ?_⟩
    simp only [Fits, extra, true_and]
    omega

-- Expected severe count with uniform tie-breaking at a common volume of 415.
theorem exchange (t : Cells) (h : Fits t) :
    (60 * 415 > (t.mh + t.ml) * 436 ↔ 3 ≤ extra t) := by
  unfold Fits at h
  unfold extra
  omega

-- The choice of r from a precision requirement is outside this counting result.
theorem coverage (sizes : List Nat) (r : Nat) (h : ∀ x ∈ sizes, r ≤ x) :
    sizes.length * r ≤ sizes.sum := by
  induction sizes with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have hs := ih (by intro x hx; exact h x (by simp [hx]))
    simp only [List.length_cons, List.sum_cons, Nat.succ_mul]
    omega

-- Late good outcomes come from early good, early unknown or newly good.
theorem victoria (a b : Nat) (tx : 84 ≤ 30 + 29 + a) (ctrl : 81 ≤ 31 + 23 + b) :
    52 ≤ a+b := by omega


-- Retain the separate model and clinician flags, assuming the printed
-- clinician count 191. Fix the unreported severe additions at k=3 as a
-- sensitivity slice, not an observation. x severe cases in the 170 both,
-- 57-x in the 245 model only, 3 in the 21 extra, 0 in the 161 neither.
-- Score is 8330 times expected coverage when b, m, j slots are assigned
-- within the first three categories, uniformly breaking ties. Unused
-- slots can be filled from the fourth provided at most 161 are left.
def value (x b m j : Int) : Int :=
  x * (49*b - 34*m) + 1938*m + 1190*j

def Reaches (x : Int) : Prop :=
  ∃ b m j : Int, 0 ≤ b ∧ b ≤ 170 ∧ 0 ≤ m ∧ m ≤ 245 ∧ 0 ≤ j ∧ j ≤ 21 ∧
    92 ≤ b+m+j ∧ b+m+j ≤ 253 ∧ 51*8330 ≤ value x b m j

theorem boundary (x : Int) (lo : 0 ≤ x) (hi : x ≤ 57) :
    Reaches x ↔ x ≤ 7 ∨ 45 ≤ x := by
  constructor
  · rintro ⟨b, m, j, hb, hb', hm, hm', hj, hj', _, hsum, hval⟩
    unfold value at hval
    by_cases left : x ≤ 7
    · exact Or.inl left
    right
    by_cases right : 45 ≤ x
    · exact right
    by_cases sign : 0 ≤ 49*b - 34*m
    · have h := Int.mul_le_mul_of_nonneg_right (show x ≤ 44 by omega) sign
      omega
    · have h := Int.mul_le_mul_of_nonpos_right (show 8 ≤ x by omega)
        (show 49*b - 34*m ≤ 0 by omega)
      omega
  · rintro (h | h)
    · refine ⟨0, 245, 8, ?_⟩
      unfold value
      omega
    · refine ⟨170, 62, 21, ?_⟩
      unfold value
      omega

end Learning
