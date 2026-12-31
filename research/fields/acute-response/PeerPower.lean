import Std
namespace PeerPower

-- Whole percent, nearest with half up. Common unweighted count interpretation.
def fits (n kept pct : Nat) : Prop :=
  (2*pct-1)*n ≤ 200*kept ∧ 200*kept < (2*pct+1)*n

theorem feasible (a b : Nat) (ha : fits a 403 51) (hb : fits b 102 46) :
    1003 ≤ a+b ∧ a+b ≤ 1022 ∧ a+b ≠ 896 ∧ a+b ≠ 1042 := by
  unfold fits at *
  omega

theorem extremes : fits 783 403 51 ∧ fits 220 102 46 ∧
    fits 798 403 51 ∧ fits 224 102 46 := by unfold fits; decide

theorem otherTrial (a b : Nat) (ha : fits a 86 86) (hb : fits b 53 85) :
    a = 100 ∧ b = 62 ∧ a+b = 162 := by
  unfold fits at *
  omega

-- Self-efficacy in hundredths. Program effects indexed by setting and governance.
theorem changes :
    ((5174 : Int)-4821)-(5253-5169) = 269 ∧
    ((4596 : Int)-4669)-(4795-4710) = -158 := by decide

-- If the two observed contrasts were causal, a common within-setting
-- governance advantage g could still have either sign. Missing cells are
-- staff-led at the first setting and participatory at the second.
theorem compatible (g : Int) (lo : -427 ≤ g) (hi : g ≤ 427) :
    ∃ x y : Int, 269-x = g ∧ y-(-158) = g ∧
      -6000 ≤ x ∧ x ≤ 6000 ∧ -6000 ≤ y ∧ y ≤ 6000 := by
  exact ⟨269-g, g-158, by omega⟩
end PeerPower
