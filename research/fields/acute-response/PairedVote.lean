import Std

namespace PairedVote

-- Bits from high to low are 125b, 145, 183, 221, 96, 126, cytology.
-- A cell stores a pattern and its multiplicity, never a patient record.
abbrev Hist := List (Nat × Nat)

def count (h : Hist) (f : Nat → Nat) : Nat :=
  (h.map fun (i,n) => n * f i).sum

def bit (i j : Nat) := i / 2^j % 2
def four (i : Nat) := bit i 6 + bit i 5 + bit i 4 + bit i 3
def six (i : Nat) := four i + bit i 2 + bit i 1
def cyt (i : Nat) := bit i 0
def panel (i : Nat) := if four i + cyt i ≥ 3 then 1 else 0

def report (h : Hist) : List Nat :=
  [count h (fun _ => 1)] ++
  ([6,5,4,3,2,1,0].map fun j => count h (fun i => bit i j)) ++
  [count h (fun i => if six i ≥ 4 then 1 else 0),
   count h (fun i => if four i ≥ 3 then 1 else 0),
   count h (fun i => if six i + cyt i ≥ 4 then 1 else 0), count h panel]

def gained (h : Hist) := count h (fun i => panel i * (1 - cyt i))
def lost (h : Hist) := count h (fun i => cyt i * (1 - panel i))
def eitherTest (h : Hist) := count h (fun i => max (cyt i) (panel i))

def a : Hist := [(30,6),(57,2),(59,4),(73,6),(74,9),(82,1),(83,6),(91,15),
  (95,9),(110,4),(112,4),(119,12),(123,26)]
def b : Hist := [(21,4),(49,1),(63,7),(67,12),(73,3),(77,4),(83,4),(91,25),
  (119,2),(122,24),(123,4),(127,14)]
def controls : Hist := [(10,10),(18,10),(40,4),(44,1),(66,13),(80,3),(86,3),(112,2)]
def target : List Nat := [104,92,52,85,81,31,92,80,76,76,84,88]

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

theorem sameReports : report a = target ∧ report b = target := by decide +kernel
theorem caseSwitches :
    (gained a, lost a, eitherTest a) = (8,0,88) ∧
    (gained b, lost b, eitherTest b) = (24,16,104) := by decide +kernel
theorem controlCheck :
    report controls = [46,21,7,18,15,4,36,0,3,2,3,2] ∧
    eitherTest controls = 2 := by decide +kernel

theorem sharpBounds (both onlyCyt onlyPanel neither : Nat)
    (n : both + onlyCyt + onlyPanel + neither = 104)
    (c : both + onlyCyt = 80) (p : both + onlyPanel = 88) :
    onlyCyt ≤ 16 ∧ onlyPanel = onlyCyt + 8 ∧
    88 ≤ both + onlyCyt + onlyPanel ∧ both + onlyCyt + onlyPanel ≤ 104 := by omega

theorem noRecovery (f : List Nat → Nat)
    (correct : ∀ h, report h = target → f (report h) = lost h) : False := by
  have ha := correct a sameReports.1
  have hb := correct b sameReports.2
  have ea : lost a = 0 := by decide +kernel
  have eb : lost b = 16 := by decide +kernel
  rw [sameReports.1, ea] at ha
  rw [sameReports.2, eb] at hb
  omega

#print axioms noRecovery
#print axioms caseSwitches
#print axioms controlCheck
#print axioms sharpBounds
end PairedVote
