import Std
namespace SeverityShape
abbrev Arm := List (Nat × Nat)
abbrev Trial := List Arm
def low : Trial :=
  [[(14,2),(15,13),(22,1),(23,4),(24,3),(25,4),(27,2)],
   [(15,15),(20,1),(22,1),(24,1),(25,9)],
   [(15,13),(18,1),(21,2),(22,9),(25,1)]]
def high : Trial :=
  [[(16,17),(17,1),(20,2),(23,3),(25,3),(30,3)],
   [(16,12),(18,6),(19,4),(20,1),(30,4)],
   [(16,6),(17,9),(18,2),(19,7),(30,2)]]
def moments (a : Arm) : Nat × Nat × Nat :=
  ((a.map Prod.snd).sum, (a.map fun (x,n) => n*x).sum,
    (a.map fun (x,n) => n*x*x).sum)
def above (t : Trial) : Nat :=
  (t.flatten.map fun (x,n) => if 16 ≤ x then n else 0).sum
def qualifies (t : Trial) : Bool :=
  decide (7 * (t.flatten.map Prod.snd).sum ≤ 10 * above t)
theorem collision : low.map moments = high.map moments := by decide
theorem counts : above low = 39 ∧ above high = 82 := by decide
theorem impossible (f : List (Nat × Nat × Nat) → Bool)
    (h : ∀ t : Trial, f (t.map moments) = qualifies t) : False := by
  have eq := h low
  rw [collision, h high] at eq
  exact (by decide : qualifies high ≠ qualifies low) eq
#print axioms impossible
end SeverityShape
