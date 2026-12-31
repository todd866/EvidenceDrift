import Std

-- Fixed-point isotope units. For five ordered positions in value order,
-- removing the lowest or highest changes the span. Three omissions leave it.
theorem four_of_five (a b c d e : Int)
    (h₁ : a ≤ b) (h₂ : b ≤ c) (h₃ : c ≤ d) (h₄ : d ≤ e) :
    let sum := (e-b) + 3*(e-a) + (d-a)
    sum = 4*e + d - b - 4*a ∧ 4*(e-a) ≤ sum ∧ sum ≤ 5*(e-a) := by
  dsimp
  omega

-- Simple two-zone model. The same zone history acts on both isotope
-- channels with different fixed contrasts. A bound on local contributions
-- to an adjacent difference in each channel constrains the zone change.
theorem two_channels (carbon oxygen dc dox move localC localO capC capO : Int)
    (hc : carbon = dc * move + localC) (ho : oxygen = dox * move + localO)
    (bc : -capC ≤ localC ∧ localC ≤ capC)
    (bo : -capO ≤ localO ∧ localO ≤ capO) :
    (carbon - capC ≤ dc * move ∧ dc * move ≤ carbon + capC) ∧
    (oxygen - capO ≤ dox * move ∧ dox * move ≤ oxygen + capO) := by
  omega

theorem unrestricted_local (carbon oxygen dc dox move : Int) :
    ∃ c o : Int, carbon = dc * move + c ∧ oxygen = dox * move + o := by
  exact ⟨carbon - dc * move, oxygen - dox * move, by omega⟩
