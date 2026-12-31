import Std
namespace RecurrentMI

-- MIND-IT Table 5. A strict reduction in crude risk is impossible
-- with six intervention events and no control events.
theorem direction : 6 * 118 > 0 * 196 := by decide

-- An ordinary unweighted binary Cox partial likelihood without ties
-- contributes p(1-p) information per event, at most 1/4.
-- Given 4 I <= events and I * SE^2 = 1, any proposed SE <= 0.1
-- needs at least 400 events. Scale squared SE and I in integer units.
theorem event_floor (events info scale : Nat)
    (positive : 0 < scale) (cap : 4 * info ≤ events * scale)
    (precision : 100 * scale ≤ info) : 400 ≤ events := by
  apply Nat.le_of_not_lt
  intro h
  have hlt := Nat.mul_lt_mul_of_pos_right (show events < 400 by omega) positive
  omega

theorem incompatible (events info scale : Nat)
    (positive : 0 < scale) (cap : 4 * info ≤ events * scale)
    (precision : 100 * scale ≤ info) (firstEvent : events ≤ 331) : False := by
  have := event_floor events info scale positive cap precision
  omega
end RecurrentMI
