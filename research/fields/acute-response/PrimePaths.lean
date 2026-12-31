import Std
namespace PrimePaths
-- The two sets of repeat remitters at 24 are drawn from those who
-- remitted at 18 and other prior remitters. Fresh remitters are fixed.
theorem overlap (prior last penultimate fresh k : Nat)
    (h : penultimate ≤ prior) (hf : fresh ≤ last) :
    (∃ other : Nat, k ≤ penultimate ∧ other ≤ prior - penultimate ∧
      k + other + fresh = last) ↔
    k ≤ penultimate ∧ k ≤ last - fresh ∧ last - fresh + penultimate ≤ prior + k := by
  constructor
  · rintro ⟨other, a, b, c⟩
    omega
  · intro h
    exact ⟨last - fresh - k, by omega, by omega, by omega⟩

theorem guided (k : Nat) (h : k ≤ 119) :
    ∃ other : Nat, k ≤ 119 ∧ other ≤ 261 - 119 ∧ k + other + 11 = 130 := by
  apply (overlap 261 130 119 11 k (by decide) (by decide)).mpr
  omega

theorem usual (k : Nat) (h : k ≤ 105) :
    ∃ other : Nat, k ≤ 105 ∧ other ≤ 247 - 105 ∧ k + other + 21 = 126 := by
  apply (overlap 247 126 105 21 k (by decide) (by decide)).mpr
  omega
end PrimePaths

namespace PrimePaths
-- g,u count documented remissions at BOTH visits. Compare per randomised.
-- Cross multiply relative retention (g/119)/(u/105) when u > 0.
theorem retention (g u : Nat) :
    g*978 > u*966 ↔ (g*105)*(119*978) > (u*119)*(105*966) := by omega

theorem smallChange :
    70*978 > 65*966 ∧ 65*978 < 70*966 := by decide

-- Extra positives among unobserved usual-care visits alone.
theorem tip (x : Nat) : (490+x)*966 ≥ 587*978 ↔ x ≥ 105 := by omega
end PrimePaths
