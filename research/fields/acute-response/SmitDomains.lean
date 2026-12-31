import Std

-- Thousandths, rounded outward. V is squared contrast SE.
-- The two sample mean variances are bounded by SD^2 / 2 for n >= 2.
theorem salzer_independent_raw_means_impossible (V : Nat)
    (reported : 9825^2 ≤ V)
    (raw : 2 * V ≤ 6815^2 + 7095^2) : False := by
  omega

-- A common continuous scaling of both central values could match the
-- contrast. These bounds only check the squared range for the alternative.
example : 6805^2 + 7085^2 < (9830:Nat)^2 ∧
          (9830:Nat)^2 < 6815^2 + 7095^2 := by decide

-- Summed activity-days cannot identify distinct days active.
def activityDays (xs : List (Nat × Nat)) := xs.map (fun x => x.1 + x.2)
def distinctDays (xs : List (Nat × Nat)) := xs.map (fun x => max x.1 x.2)
example : (activityDays [(1,1),(0,0)]).sum = (activityDays [(1,0),(0,1)]).sum ∧
          (distinctDays [(1,1),(0,0)]).sum ≠ (distinctDays [(1,0),(0,1)]).sum := by decide
