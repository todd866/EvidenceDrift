namespace NoteCheck

-- A two-valued scorer cannot preserve a separate abstention once
-- the same output has been assigned to both states.
inductive Reply where | positive | negative | unknown

def score : Reply → Bool
  | .positive => true
  | _ => false

theorem lost : ¬ ∃ recover : Bool → Reply, ∀ r, recover (score r) = r := by
  rintro ⟨f, h⟩
  have a : f false = .negative := h .negative
  have b : f false = .unknown := h .unknown
  cases a.symm.trans b

theorem matrixGap : 45 + 4 + 8 + 40 + 3 = 100 := by decide

-- P0 balanced accuracy in ten-thousandths, including rounding of all three
-- reported means. 98.8% specificity cannot fit 42.6% and 66.2%.
theorem incompatible (sens spec bal : Nat)
    (s : 4255 ≤ sens) (p : 9875 ≤ spec) (b : bal ≤ 6625) :
    sens + spec ≠ 2 * bal := by omega
end NoteCheck
