namespace BrowRear

-- One unit spring in parallel with two springs in series.
-- Load is 15 ticks. Both the parallel spring and rear spring have unit
-- stiffness, so their forces are equal numerically to their extensions.
def balanced (frontK travel rear : Nat) : Prop :=
  rear ≤ travel ∧ travel + rear = 15 ∧ frontK * (travel - rear) = rear

theorem smaller_travel_larger_rear (x y u v : Nat)
    (before : balanced 1 x y) (after : balanced 2 u v) :
    u < x ∧ y < v := by
  unfold balanced at *
  omega

theorem witnesses : balanced 1 10 5 ∧ balanced 2 9 6 := by
  unfold balanced
  decide

end BrowRear
