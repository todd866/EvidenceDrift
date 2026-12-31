namespace BlockAudit

-- Per block, count assignments of two of four patients to the early arm.
-- Entries are multiplicities of zero, one and two successes in that arm.
def weights : Nat → Nat × Nat × Nat
  | 0 => (6,0,0)
  | 1 => (3,3,0)
  | 2 => (1,4,1)
  | 3 => (0,3,3)
  | _ => (0,0,6)

def extend (m : Nat) (v : List Nat) : List Nat :=
  let (a,b,c) := weights m
  List.zipWith (· + ·) ((v.map (a * ·)) ++ [0,0])
    (List.zipWith (· + ·) (0 :: (v.map (b * ·)) ++ [0]) (0 :: 0 :: v.map (c * ·)))

def dist (ms : List Nat) := ms.foldl (fun v m => extend m v) [1]

-- Generate nondecreasing profiles, including every order type.
def patterns : Nat → Nat → List (List Nat)
  | 0, _ => [[]]
  | n+1, start => (List.range (5-start)).flatMap fun j =>
    (patterns n (start+j)).map fun tail => (start+j) :: tail

def compatible := ((patterns 5 0).filter fun ms => ms.sum == 10).map dist
  |>.filter fun v => v[7]! > 0

def extreme (v : List Nat) := (v.take 4).sum + (v.drop 7).sum

set_option maxRecDepth 10000
set_option maxHeartbeats 5000000

theorem certificate :
    compatible.length = 9 ∧
    compatible.all (fun v => v.sum == 7776 && 648 ≤ extreme v && extreme v ≤ 1812) = true ∧
    compatible.any (fun v => extreme v == 648) = true ∧
    compatible.any (fun v => extreme v == 1812) = true := by decide

end BlockAudit

namespace BlockAudit
set_option maxRecDepth 10000
set_option maxHeartbeats 5000000

-- Three thoracotomy patients and four drainage patients. If one person had
-- both, six controls had any intervention, against one early patient.
def six := ((patterns 5 0).filter fun ms => ms.sum == 7)
  |>.filter fun ms => (dist ms)[1]! > 0

def below (ms : List Nat) : Bool :=
  let v := dist ms
  20 * ((v.take 2).sum + (v.drop 6).sum) < v.sum

theorem minimal_query : six.length = 5 ∧
    six.all (fun ms => below ms == (ms.contains 0 && ms.contains 3)) = true ∧
    six.any (fun ms => below ms) = true ∧
    six.any (fun ms => !below ms) = true := by decide
end BlockAudit
