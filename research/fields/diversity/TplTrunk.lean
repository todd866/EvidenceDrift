import Std
-- Rounded metre distances. With full land cost for smaller channels,
-- pricing major reaches in thousandths gives an exact last passing price.
theorem crossing (price : Nat) :
    1000 * (119914 + 40117) + price * 483272 < 1000 * 407230 ↔ price ≤ 511 := by omega
