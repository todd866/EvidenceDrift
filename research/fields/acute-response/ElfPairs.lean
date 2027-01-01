import Std

namespace ElfPairs

/-- Lists index synthetic score positions. Each natural number in a group
list identifies a tissue and collection centre within that fold. -/
structure Fold where
  negatives : List Nat
  slots : List Nat
  low : List Nat
  high : List Nat

def scores (f : Fold) : List Nat × List Nat :=
  ((List.range f.negatives.length).map (fun i => 2*i+1), f.slots.map (fun i => 2*i))

def above (threshold : Nat) (xs : List Nat) :=
  (xs.filter (fun s => decide (threshold ≤ s))).length

def rocPoint (f : Fold) (threshold : Nat) : Nat × Nat :=
  (above threshold (scores f).1, above threshold (scores f).2)

theorem allThresholds (f : Fold) (a b : List Nat) (t : Nat) :
    rocPoint {f with low := a, high := b} t = rocPoint f t := rfl

def within (f : Fold) (groups : List Nat) : Nat :=
  ((f.slots.zip groups).map fun p =>
    ((f.negatives.take p.1).filter (fun g => g == p.2)).length).sum

def pairs (f : Fold) (groups : List Nat) : Nat :=
  (groups.map fun x => (f.negatives.filter (fun g => g == x)).length).sum

def check (f : Fold) (u n m l h : Nat) : Bool :=
  f.slots.length == f.low.length && f.slots.length == f.high.length &&
  (f.low ++ f.high).all (fun x => (f.low.filter (· == x)).length == (f.high.filter (· == x)).length) &&
  f.slots.all (fun t => decide (t ≤ f.negatives.length)) &&
  f.slots.sum == u && f.slots.length * f.negatives.length == n &&
  pairs f f.low == m && pairs f f.high == m &&
  within f f.low == l && within f f.high == h

def fold189x266 : Fold := ⟨[2, 0, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 1, 1, 1, 1, 5, 5, 5], [0, 2, 6, 11, 13, 13, 14, 16, 19, 19, 19, 19, 19, 19], [0, 1, 1, 1, 5, 5, 5, 5, 6, 0, 2, 2, 2, 2], [6, 0, 2, 2, 2, 2, 0, 1, 1, 5, 5, 5, 5, 1]⟩
theorem checked_fold189x266 : check fold189x266 189 266 30 5 30 = true := by decide +kernel

def fold185x252 : Fold := ⟨[5, 5, 5, 4, 2, 2, 6, 6, 6, 6, 0, 0, 0, 3, 3, 3, 1, 1], [4, 4, 9, 11, 11, 11, 14, 15, 16, 18, 18, 18, 18, 18], [0, 0, 1, 1, 1, 3, 1, 1, 1, 4, 4, 2, 2, 2], [4, 4, 2, 2, 2, 1, 0, 0, 3, 1, 1, 1, 1, 1]⟩
theorem checked_fold185x252 : check fold185x252 185 252 29 8 27 = true := by decide +kernel

def fold178x234 : Fold := ⟨[4, 4, 4, 4, 4, 4, 4, 4, 3, 0, 0, 0, 6, 6, 1, 1, 1, 5], [0, 7, 7, 10, 14, 16, 17, 17, 18, 18, 18, 18, 18], [4, 3, 1, 6, 1, 5, 5, 5, 2, 2, 2, 2, 3], [2, 2, 2, 3, 6, 3, 1, 1, 5, 5, 5, 4, 2]⟩
theorem checked_fold178x234 : check fold178x234 178 234 21 1 21 = true := by decide +kernel

def fold185x234 : Fold := ⟨[1, 1, 2, 5, 5, 5, 5, 4, 4, 4, 4, 4, 6, 6, 6, 6, 0, 0], [5, 10, 10, 11, 13, 14, 16, 16, 18, 18, 18, 18, 18], [6, 6, 6, 6, 3, 0, 0, 0, 2, 1, 1, 1, 1], [1, 1, 1, 1, 2, 3, 6, 6, 6, 6, 0, 0, 0]⟩
theorem checked_fold185x234 : check fold185x234 185 234 31 9 31 = true := by decide +kernel

def fold189x234 : Fold := ⟨[5, 5, 5, 5, 5, 5, 1, 1, 1, 0, 0, 0, 4, 4, 4, 2, 2, 2], [9, 9, 11, 12, 12, 13, 15, 18, 18, 18, 18, 18, 18], [0, 0, 2, 2, 2, 2, 2, 3, 1, 1, 1, 4, 4], [1, 1, 1, 0, 0, 3, 4, 2, 2, 2, 2, 2, 4]⟩
theorem checked_fold189x234 : check fold189x234 189 234 36 15 36 = true := by decide +kernel

end ElfPairs
