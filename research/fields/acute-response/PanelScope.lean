import Std

/- Synthetic case-minus-control margins in five strata of equally weighted
   comparisons. All four scores avoid ties. Each stratum can be realized
   by a fixed zero-valued case and controls at the negative margins.
   No original patient measurements or fitted scoring rule are assumed. -/
namespace PanelScope
structure Margin where
  a : Int
  b : Int
  tissue : Int

def pairs : List (Nat × Margin) :=
  [(250, ⟨1,1,0⟩), (175, ⟨2,-1,0⟩), (31, ⟨-1,2,0⟩),
   (27, ⟨-1,-1,3⟩), (17, ⟨-1,-1,0⟩)]

def swap (m : Margin) : Margin := ⟨m.b,m.a,m.tissue⟩
def plasma (m : Margin) := m.a + m.b
def full (m : Margin) := plasma m + m.tissue
def world (flip : Bool) : Margin → Margin := if flip then swap else id
def wins (score : Margin → Int) :=
  (pairs.map fun (n,m) => if score m > 0 then n else 0).sum

theorem panels_invariant (m : Margin) :
    plasma (swap m) = plasma m ∧ full (swap m) = full m := by
  simp [plasma, full, swap, Int.add_comm]

theorem witness :
    (pairs.map Prod.fst).sum = 500 ∧
    pairs.all (fun p => [Margin.a, Margin.b, plasma, full].all
      (fun f => f p.2 != 0)) = true ∧
    wins plasma = 456 ∧ wins full = 483 ∧
    wins Margin.a = 425 ∧ wins (Margin.a ∘ swap) = 281 := by
  decide

theorem no_decoder (decode : Nat → Nat → Nat) :
    ¬ (∀ flip : Bool,
       decode (wins (plasma ∘ world flip)) (wins (full ∘ world flip)) =
       wins (Margin.a ∘ world flip)) := by
  intro h
  have left := h false
  have right := h true
  change decode 456 483 = 425 at left
  change decode 456 483 = 281 at right
  exact (by decide : (425 : Nat) ≠ 281) (left.symm.trans right)
end PanelScope
