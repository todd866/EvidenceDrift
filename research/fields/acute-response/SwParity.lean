import Std

namespace SwParity

-- A background label is fixed within a quartet. The other three vary.
inductive Label where
  | absent | present | x | y | z

def bit (l : Label) (x y z : Bool) : Bool :=
  match l with
  | .absent => false
  | .present => true
  | .x => x
  | .y => y
  | .z => z

def count (odd : Bool) (f : Bool → Bool → Bool → Bool) : Nat :=
  (f false false odd).toNat + (f false true (!odd)).toNat +
  (f true false (!odd)).toNat + (f true true odd).toNat

-- Taking i = j covers each single marginal.
theorem preserve_pairs (i j : Label) :
    count false (fun a b c => bit i a b c && bit j a b c) =
    count true (fun a b c => bit i a b c && bit j a b c) := by
  cases i <;> cases j <;> decide

theorem triple_changes :
    count false (fun a b c => a && b && c) = 0 ∧
    count true (fun a b c => a && b && c) = 1 := by decide

theorem ranking_reverses :
    110 * 476 < 138 * 482 ∧ 138 * 482 < (110 + 55) * 476 := by decide

end SwParity
