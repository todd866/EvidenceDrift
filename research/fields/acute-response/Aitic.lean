import Std

namespace Aitic

-- Only invasive cancers detected by exactly one strategy.
-- Cells are grade III only, node positive only, both, neither.
def Fits (n g p u : Nat) : Prop :=
  ∃ x y z w : Nat, x + y + z + w = n ∧
    x + z = g ∧ y + z = p ∧ x + y + z = u

theorem bounds (n g p u : Nat) :
    Fits n g p u ↔ g ≤ u ∧ p ≤ u ∧ u ≤ n ∧ u ≤ g + p := by
  unfold Fits
  constructor
  · rintro ⟨x,y,z,w,h⟩
    omega
  · intro h
    exact ⟨u-p, u-g, g+p-u, n-u, by omega⟩

-- Digital mammography and tomosynthesis margins from Table 4.
def Compatible (a s : Nat) : Prop :=
  ∃ ad ab sd sb : Nat, Fits 21 5 1 ad ∧ Fits 10 1 2 ab ∧
    Fits 4 0 2 sd ∧ Fits 11 3 4 sb ∧ a = ad + ab ∧ s = sd + sb

theorem range (a s : Nat) :
    Compatible a s ↔ 7 ≤ a ∧ a ≤ 9 ∧ 6 ≤ s ∧ s ≤ 9 := by
  unfold Compatible
  simp only [bounds]
  constructor
  · rintro ⟨ad,ab,sd,sb,h⟩
    omega
  · intro h
    exact ⟨min 6 (a-2), a-min 6 (a-2), 2, s-2, by omega⟩

theorem bothSigns : Compatible 7 9 ∧ Compatible 9 6 := by
  simp only [range]
  omega

-- The common detections cancel. The released joint counts pick one
-- feasible configuration with an excess of one, despite fifteen switches.
theorem observed : Fits 21 5 1 5 ∧ Fits 10 1 2 3 ∧
    Fits 4 0 2 2 ∧ Fits 11 3 4 5 := by
  simp only [bounds]
  omega

end Aitic
