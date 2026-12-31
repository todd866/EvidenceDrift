import Std

-- The same change in hit rate can yield either sign of mean benefit.
-- When choices differ, each newly correct decision gains its trial margin.
theorem nine_more_wins :
    18 - 9 = (9 : Int) ∧ 18 * (1 : Int) - 9 * 3 < 0 ∧ 18 * (3 : Int) - 9 * 1 > 0 := by decide

-- An evaluation against placebo with the same picks cannot distinguish
-- a learned policy from a constant active-drug rule, for any scoring function.
theorem identical_picks {T : Type} (cases : List T) (pick : T → Bool)
    (reward : T → Bool → Int) (same : ∀ t ∈ cases, pick t = true) :
    cases.map (fun t => reward t (pick t)) = cases.map (fun t => reward t true) := by
  apply List.map_congr_left
  intro t ht
  rw [same t ht]
