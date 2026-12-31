namespace Fertility

-- Odds of a/n divided by odds of b/m, rounded to three decimal places.
def fits (a n b m q : Nat) : Prop :=
  0 < a ∧ a < n ∧ 0 < b ∧ b < m ∧
  (2*q-1)*b*(n-a) ≤ 2000*a*(m-b) ∧ 2000*a*(m-b) ≤ (2*q+1)*b*(n-a)

instance (a n b m q : Nat) : Decidable (fits a n b m q) := by
  unfold fits
  infer_instance

theorem source :
    ¬ fits 69 124 70 121 1024 ∧ ¬ fits 70 121 69 124 1024 ∧
    ¬ fits 82 124 89 121 827 ∧ ¬ fits 89 121 82 124 827 ∧
    fits 69 121 70 124 1024 ∧ fits 82 121 89 124 827 ∧
    fits 70 124 69 121 977 := by decide

-- A three-edge cycle cannot close inside the rounding boxes.
-- Required relation if all three ratios come from one coherent contrast vector:
-- (VS+hCG / DYD) * (DYD / IM) = (VS+hCG / IM).
theorem cycle (a b c : Nat)
    (ha : 1983 ≤ a) (hb : 1477 ≤ b) (hc : c ≤ 1363) :
    a*b > 2000*c := by
  have := Nat.mul_le_mul ha hb
  omega

-- With a single connecting contrast and a free leaf parameter,
-- matching that contrast exactly minimises its weighted squared error.
theorem bridge {A : Type} (cost : A → Nat) (root : A → Int) (a : A)
    (d y : Int) (w : Nat) (hw : 0 < w)
    (opt : ∀ z : Int, cost a + w * (z - root a - d).natAbs^2 ≥
      cost a + w * (y - root a - d).natAbs^2) :
    y = root a + d := by
  have h := opt (root a + d)
  have hz : root a + d - root a - d = 0 := by omega
  rw [hz] at h
  by_cases bad : y = root a + d
  · exact bad
  have hp : 0 < (y - root a - d).natAbs := by omega
  have hpos := Nat.mul_pos hw (Nat.pow_pos (n := 2) hp)
  simp at h
  omega

-- Treat the displayed percentages as rates per hundred for this check.
theorem clinical_direction :
    fits 17 100 25 100 614 ∧ ¬ fits 25 100 17 100 614 := by decide

end Fertility
