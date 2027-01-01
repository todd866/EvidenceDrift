import Std
namespace NovCare

-- x and y count additional recoveries among those without yes/no rows.
theorem threshold (x y : Nat) (limit : y ≤ 188)
    (catchUp : 555 * (272 + y) ≥ 691 * (300 + x)) :
    102 ≤ y ∧ x ≤ 69 ∧ 140 * y > 188 * x + 13160 := by omega

-- In a common population, r recovered, h have the adverse outcome,
-- and b recovered without that outcome. All four cells are nonnegative.
theorem joint (n r h b : Nat) (hr : r ≤ n) (hh : h ≤ n) :
    (∃ both harmOnly neither : Nat,
      b + both = r ∧ both + harmOnly = h ∧ b + both + harmOnly + neither = n) ↔
      r - h ≤ b ∧ b ≤ r ∧ b ≤ n - h := by
  constructor
  · rintro ⟨x,y,z,h1,h2,h3⟩
    omega
  · intro h0
    exact ⟨r-b, h-(r-b), n-h-b, by omega, by omega, by omega⟩
end NovCare
