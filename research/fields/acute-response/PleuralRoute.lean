import Std

namespace PleuralRoute

-- Cancer cases only. Four cells cross the first gate and standalone marker.
-- Both and gateOnly exit to TB. Only markerOnly reaches a cancer call.
theorem surviving (both gateOnly markerOnly gate marker : Nat)
    (g : both + gateOnly = gate) (m : both + markerOnly = marker) :
    marker - gate ≤ markerOnly ∧ markerOnly ≤ marker := by omega

-- All 28 false TB calls are distributed across cancer and inflammatory cases.
-- Before seeing the matrix, every integer in this interval is attainable.
theorem sharp (k : Nat) :
    (∃ both gateOnly neither inflammatory : Nat,
      both + gateOnly + inflammatory = 28 ∧ both + k = 167 ∧
      both + gateOnly + k + neither = 170 ∧ inflammatory ≤ 95) ↔
      139 ≤ k ∧ k ≤ 167 := by
  constructor
  · rintro ⟨a,b,c,d,h₁,h₂,h₃,h₄⟩
    omega
  · intro h
    exact ⟨167 - k, 0, 3, k - 139, by omega⟩

-- Three gated cancers, no other changes. Even inclusive rounding cannot
-- give the 91.2% reported in panel e.
theorem panelConflict (both gateOnly k : Nat)
    (g : both + gateOnly = 3) (m : both + k = 167)
    (rounded : 2000 * k ≤ 1825 * 170) : False := by omega

-- 31 affected patients and nine unaffected. No possible integer true
-- negative count rounds to 86% specificity. Allow half-percent ties.
theorem dryMouth (tn : Nat) (lo : 171 * 9 ≤ 200 * tn)
    (hi : 200 * tn ≤ 173 * 9) : False := by omega

end PleuralRoute
