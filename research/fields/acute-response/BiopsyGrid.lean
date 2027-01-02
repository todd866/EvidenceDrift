import Std

namespace BiopsyGrid

abbrev Grid := List (List Nat)
def observed : Grid :=
  [[791,163,56,5,3,1],[74,157,50,6,2,0],[75,93,178,14,10,0],
   [22,19,36,22,9,0],[29,19,33,25,98,11],[8,3,6,1,15,69]]
def lo : Grid :=
  [[791,140,88,0,0,0],[97,157,29,1,5,0],[0,157,178,35,0,0],
   [66,0,0,22,20,0],[26,0,64,15,98,12],[19,0,0,0,14,69]]
def hi : Grid :=
  [[791,170,17,41,0,0],[67,157,65,0,0,0],[65,127,178,0,0,0],
   [57,0,4,22,25,0],[0,0,95,10,98,12],[19,0,0,0,14,69]]

def total (g : Grid) (p : Nat → Nat → Bool) : Nat :=
  (g.zipIdx.map fun (row,i) =>
    (row.zipIdx.map fun (n,j) => if p i j then n else 0).sum).sum
def hist (g : Grid) (f : Nat → Nat → Nat) :=
  (List.range 6).map fun k => total g (fun i j => f i j == k)
def summary (g : Grid) :=
  hist g (fun i _ => i) ++ hist g (fun _ j => j) ++ hist g max ++
  ((List.range 6).map fun k => total g (fun i j => i == k && j == k)) ++
  [total g (fun i j => decide (i > j)), total g (fun i j => decide (i < j))]
def follow (g : Grid) := total g (fun i j => i == 0 && decide (3 ≤ j))
def added (g : Grid) := total g (fun i j => decide (i < 3 ∧ 3 ≤ j))
set_option maxRecDepth 4096
set_option maxHeartbeats 4000000
theorem collision : summary lo = summary observed ∧ summary hi = summary observed := by
  decide +kernel
theorem outcomes :
    (follow lo, follow observed, follow hi) = (0,9,41) ∧
    (added lo, added observed, added hi) = (41,41,41) := by decide +kernel
theorem commonThreshold (both firstOnly secondOnly u a b : Nat)
    (hu : u = both + firstOnly + secondOnly)
    (ha : a = both + firstOnly) (hb : b = both + secondOnly) :
    secondOnly = u - a ∧ firstOnly = u - b ∧ both = a + b - u := by omega
theorem upper (afterZero afterOne afterTwo : Nat)
    (h : afterZero + afterOne + afterTwo = 41) : afterZero ≤ 41 := by omega
#print axioms collision
#print axioms outcomes
#print axioms commonThreshold
#print axioms upper
end BiopsyGrid
