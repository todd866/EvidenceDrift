import Std
namespace Petrushka

-- JAMA Tables 1 and 2. x and y are additional discontinuations.
theorem eligible (x y : Nat) (hx : x ≤ 12) :
    (41+x)*267 < (69+y)*253 := by omega

-- Hypothetical extension to all randomized, if outcomes are defined.
theorem randomized :
    41*269 < 69*271 ∧ (41+12+18)*269 > 69*271 := by decide

theorem week24 :
    77*267 < 97*253 ∧ (77+29)*267 > 97*253 := by decide

-- Risk per 1000 under an untested consultation with preferences alone.
-- A single common completion for the observed arms fixes all their outcomes.
structure World where
  usual : Nat
  preferences : Nat
  packageRisk : Nat
def observed (w : World) := (w.usual, w.packageRisk)
def improves (w : World) := w.packageRisk < w.preferences

-- Even granting exact population risks and a beneficial package, adding
-- the ranking can help or harm. Both examples allow preferences to help.
theorem component (u p : Nat) (_hu : u ≤ 1000) (hp : 0 < p) (gap : p+1 < u) :
    ∃ a b : World, observed a = (u,p) ∧ observed b = (u,p) ∧
      a.preferences < u ∧ b.preferences < u ∧
      improves a ∧ b.preferences < b.packageRisk := by
  exact ⟨⟨u,p+1,p⟩, ⟨u,p-1,p⟩, rfl, rfl, gap, by simp [improves] <;> omega⟩
end Petrushka

namespace Petrushka
-- Remove the reported switchers. Even assigning every missing eligible
-- tool outcome to no drug and every missing control to treatment keeps sign.
theorem residual (x y : Nat) (hx : x ≤ 12) :
    (26+x)*267 < (42+y)*253 := by omega

-- Reaching the design difference of 15 percentage points is possible
-- only at the most favourable completion of eligible week-eight outcomes.
theorem design (x y : Nat) (hy : y ≤ 15) :
    100*((41+x)*267) + 15*253*267 ≤ 100*((69+y)*253) ↔
    x = 0 ∧ y = 15 := by omega

-- A reversal for all randomized takes almost the entire unknown group.
theorem reversal (x y : Nat) (hx : x ≤ 30) :
    (41+x)*269 ≥ (69+y)*271 ↔
      (x = 29 ∧ y = 0) ∨ (x = 30 ∧ y ≤ 1) := by omega
end Petrushka
