import Std
-- Twice the saving in metres per journey at half price, after rounding.
theorem sharedStops (trips : Nat) :
    340000 < trips * (2 * (407230 - 109696) - 538223) ↔ 6 ≤ trips := by omega
