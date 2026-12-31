import Std

inductive Status where
  | voluntary
  | compulsory
  deriving DecidableEq

open Status

def project (xs : List Status) := (xs.count voluntary, xs.count compulsory, xs.length)
example : project [voluntary, compulsory] = project [compulsory, voluntary] ∧
    [voluntary, compulsory].head? ≠ [compulsory, voluntary].head? := by decide

-- A people have compulsory-only returns, B have both types.
-- Exactly the integer interval [A,A+B] is attainable by reordering.
theorem first_interval (a b k : Nat) :
    (∃ x : Nat, x ≤ b ∧ k = a + x) ↔ a ≤ k ∧ k ≤ a + b := by
  constructor
  · rintro ⟨x, hx, hk⟩; omega
  · intro h; exact ⟨k - a, by omega, by omega⟩

-- Two constructed arms, compared on the full outcome-known denominators.
example : 50 * 291 < 96 * 287 ∧ 78 * 291 > 50 * 287 := by decide
