namespace Appraisal

-- TA942 table 19. Each triple is point, lower and upper in hundredths.
def rows : List (Nat × Nat × Nat) :=
  [(113, 88, 146),
   (123, 71, 220),
   (130, 78, 217),
   (105, 75, 146),
   (100, 83, 120),
   (146, 93, 232),
   (97, 72, 130),
   (90, 69, 118),
   (95, 83, 110),
   (98, 79, 121),
   (108, 91, 128),
   (108, 91, 128),
   (111, 91, 135)]

-- k is a multiplicative factor in hundredths. Test [100/k,k/100].
def fits (k l h : Nat) : Bool := decide (10000 ≤ k*l ∧ h ≤ k)
def inside (k : Nat) := (rows.filter fun (_,l,h) => fits k l h).length
def central (k : Nat) := (rows.filter fun (p,_,_) => fits k p p).length

theorem spread :
    rows.length = 13 ∧
    rows.all (fun (p,l,h) => decide (l ≤ p ∧ p ≤ h ∧ l ≤ 100 ∧ 100 ≤ h)) = true ∧
    central 125 = 11 ∧ inside 125 = 2 ∧ inside 150 = 10 ∧
    inside 200 = 10 ∧ inside 232 = 13 := by decide

-- The 2.32 upper endpoint alone forces this bound on any common band.
theorem sharp (k : Nat) (ok : ∀ p l h, (p,l,h) ∈ rows → fits k l h = true) :
    232 ≤ k := by
  have t := ok 146 93 232 (by decide)
  simp [fits] at t
  exact t.2

-- Both interval endpoints were printed to two decimal places.
-- Allow rounding to half a hundredth in either direction.
theorem crossing (a b c : Nat)
    (ha : 251 ≤ a ∧ a ≤ 253) (hb : 155 ≤ b ∧ b ≤ 157)
    (hc : 181 ≤ c ∧ c ≤ 183) :
    b < c ∧ c < 200 ∧ 200 < a := by omega

-- Given margins a,b in total t, counts of both, A-only, B-only,
-- neither are x, a-x, b-x, t+x-a-b. Require nonnegativity.
def cells (t a b x : Nat) : Prop := x ≤ a ∧ x ≤ b ∧ a+b ≤ t+x

-- In each arm k is the size of the diabetes AND eGFR <30 group,
-- x or y is its primary event count. Split events and non-events.
def treated (k x : Nat) : Prop :=
  x ≤ k ∧ cells 432 218 247 x ∧ cells 2872 1307 884 (k-x)
def control (k y : Nat) : Prop :=
  y ≤ k ∧ cells 558 306 317 y ∧ cells 2747 1209 834 (k-y)

theorem exact500 (x y : Nat) :
    (treated 500 x ↔ 33 ≤ x ∧ x ≤ 218) ∧
    (control 500 y ↔ 65 ≤ y ∧ y ≤ 306) := by
  unfold treated control cells
  omega

def flip (k : Nat) : Prop :=
  (∃ x y, treated k x ∧ control k y ∧ x < y) ∧
  (∃ x y, treated k x ∧ control k y ∧ y < x)

theorem exactlyWhen (k : Nat) : flip k ↔ 66 ≤ k ∧ k ≤ 1051 := by
  unfold flip treated control cells
  constructor
  · rintro ⟨_, x,y,hx,hy,h⟩
    omega
  · intro h
    refine ⟨⟨max 33 (k-884), min k 306, ?_⟩, ⟨min k 218, max 65 (k-834), ?_⟩⟩ <;> omega
end Appraisal
