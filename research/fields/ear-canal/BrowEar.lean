import Std
namespace BrowEar

-- Counts in the enrolled cohorts. Affected people have at most
-- two positive ears. Missing control ears can each add at most one case.
theorem inland (kayakers controls : Nat)
    (k : 107 ≤ 2 * kayakers) (c : controls ≤ 2 + (130 - 115)) :
    100 * (65 * kayakers) > 100 * (92 * controls) + 32 * (65 * 92) := by omega

-- With all three positives in a single series, removing that series
-- leaves no contrast, whatever the brow ranking in the other series.
theorem between (positive negative lone : Nat) (one : lone = 1) :
    positive * (negative + lone) = positive * negative + positive := by
  simp [one, Nat.mul_add]
end BrowEar
