import Std

-- Fixed scores. Removing C leaves existing unique W and E winners in place.
-- Newly available E winners come from C winners or omitted ties.
theorem necessaryForParity (w e c omitted newE : Nat)
    (bound : newE ≤ e + c + omitted) (parity : w ≤ newE) :
    w ≤ e + c + omitted := by omega

-- Double pixel units, ±2 pixels on each of five bars.
theorem omittedBound (w e c t : Nat) (hw : 416 ≤ w)
    (he : e ≤ 86) (hc : c ≤ 149) (parity : w ≤ e + c + t) :
    181 ≤ t ∧ 1000 * t ≥ 217 * (w + e + c + t) := by omega

-- Sharp for the central readout if all reassignments favour E.
example : 424 = 78 + 145 + 201 ∧ 424 > 78 + 145 + 200 := by decide
