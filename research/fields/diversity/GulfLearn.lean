import Std

-- Fixed offsets x,y can be served if their open slots overlap at least once.
def overlap (v w a b x y : Nat) : Bool :=
  (List.range 11).any fun t =>
    decide ((x + v*t)%11 < a ∧ (y + w*t)%11 < b)

def covered (v w a b : Nat) : Nat :=
  ((List.range 11).flatMap fun x =>
    (List.range 11).filter fun y => overlap v w a b x y).length

theorem fixedCD : covered 2 3 3 4 = 121 := by native_decide
theorem fixedBD : covered 4 3 2 4 = 66 := by native_decide

-- At A's opening, all possible triples of remaining phases.
def triples := (List.range 11).flatMap fun b =>
  (List.range 11).flatMap fun c => (List.range 11).map fun d => (b,c,d)

def targetNine := triples.filter fun (b,c,d) => (b + 22 - c - d)%11 == 9

theorem copyRelation :
    targetNine.length = 121 ∧
    (targetNine.filter fun (b,c,d) => decide (b < 2 ∧ c < 3 ∧ d < 4)).length = 6 :=
  by native_decide
