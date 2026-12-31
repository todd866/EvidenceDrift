import Std
namespace Forecast

-- A signal can be the pair of isotope estimates, or a full distribution.
inductive Branch where
  | one | two | three
  deriving DecidableEq

def substitute (prior middle : Bool) : Branch :=
  if prior then .one else if middle then .three else .two

-- As long as these categories agree, every prediction by branch has
-- a prediction using only source history and period with the same fit.
theorem equal_on_sample {Row Signal : Type} (line : Row → Branch)
    (prior middle : Row → Bool)
    (same : ∀ i, line i = substitute (prior i) (middle i))
    (f : Branch → Signal) :
    ∃ g : Bool → Bool → Signal, ∀ i, f (line i) = g (prior i) (middle i) := by
  exact ⟨fun p m => f (substitute p m), fun i => congrArg f (same i)⟩

-- A new entry in a different branch in the same source-period cell
-- can separate the two supplied predictions if the two signals differ.
theorem divergence {Signal : Type} (f : Branch → Signal)
    (distinct : f .two ≠ f .three) :
    f .two ≠ f (substitute false true) := distinct

-- Inclusive calibrated limits for the five newly dated records.
theorem window (lo hi : Int) (a : 3385 < lo) (b : lo ≤ 5480)
    (c : 6395 ≤ hi) (d : hi < 7690) (t : Int)
    (regions : t ≤ 3385 ∨ (5480 ≤ t ∧ t ≤ 6395) ∨ 7690 ≤ t) :
    (lo ≤ t ∧ t ≤ hi) ↔ (5480 ≤ t ∧ t ≤ 6395) := by omega
end Forecast
