namespace HubBlind

-- Within any fold a positive distance slope decreases training loss
-- precisely when twice the cross product exceeds slope times distance
-- sum of squares. Units are integers after common scaling.
theorem gain (s cross norm slope : Int) (pos : 0 < slope) :
    s - slope * (2 * cross - slope * norm) < s ↔ slope * norm < 2 * cross := by
  constructor
  · intro h
    apply Classical.byContradiction
    intro bad
    have le : 2 * cross - slope * norm ≤ 0 := by omega
    have z := Int.mul_nonpos_of_nonneg_of_nonpos (Int.le_of_lt pos) le
    omega
  · intro h
    have z := Int.mul_pos pos (show 0 < 2 * cross - slope * norm by omega)
    omega

end HubBlind
