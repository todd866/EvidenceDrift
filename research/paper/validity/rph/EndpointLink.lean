namespace EndpointLink

-- For e events among 1147, LR+ = a*(1147-e)/(e*(n-a)).
-- Half-unit rounding intervals in hundredths, with both ties admitted.
def fits (n a shown e : Nat) : Prop :=
  (2*shown-1)*(n-a)*e ≤ 200*a*(1147-e) ∧
  200*a*(1147-e) ≤ (2*shown+1)*(n-a)*e

theorem totals (e : Nat) :
    (fits 204 1 5 e ∧ fits 49 2 39 e ∧ fits 88 2 21 e) ↔
    (e = 112 ∨ e = 113) := by
  unfold fits
  omega

theorem aggregate (e : Nat) (h : fits 434 6 72 e) : e = 22 := by
  unfold fits at h
  omega

theorem incompatible (e : Nat) (all : fits 434 6 72 e)
    (aspirin : fits 204 1 5 e) : False := by
  have := aggregate e all
  unfold fits at aspirin
  omega

-- Compare the unrounded LR+ to one by clearing positive denominators.
theorem crosses : 2 * 1147 > 49 * 22 ∧ 2 * 1147 < 49 * 112 ∧
    2 * 1147 > 88 * 22 ∧ 2 * 1147 < 88 * 112 := by decide
end EndpointLink
