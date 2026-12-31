namespace Readback

-- One index order. A clarification can also be a benign query.
structure Path where
  defect : Bool
  intercept : Bool
  detected : Bool
  benign : Bool
  rescued : Bool
  administered : Bool
  susceptible : Bool

def caught (p : Path) := p.defect && p.intercept
def residual (p : Path) := p.defect && !caught p
def signal (p : Path) := residual p && p.detected
def flag (p : Path) := signal p || p.benign
def recovery (p : Path) := signal p && p.rescued
def exposure (p : Path) := residual p && !recovery p && p.administered
def injury (p : Path) := exposure p && p.susceptible

theorem reconstruct (p : Path) : p.defect = (caught p || residual p) := by
  unfold residual caught
  cases p.defect <;> cases p.intercept <;> rfl

-- Complete process trace through administration, without susceptibility.
def traceOrder (p : Path) :=
  (flag p, caught p, residual p, signal p, recovery p, p.administered, exposure p)

theorem process_insufficient :
    ∃ p q, traceOrder p = traceOrder q ∧ flag p = false ∧ injury p ≠ injury q := by
  exact ⟨⟨true,false,false,false,false,true,true⟩,
         ⟨true,false,false,false,false,true,false⟩, by decide⟩

-- At round level x,y count previously affected rounds with no late flag.
-- Assumes all flags are true and arise from original defects.
theorem tipping (x y : Nat) :
    (11+x)*72 > (55+y)*52 ↔ 18*x > 517 + 13*y := by omega

theorem first_reversal (x : Nat) :
    (11+x)*72 > 55*52 ↔ x ≥ 29 := by omega

theorem observed_order : 22*3156 < 63*2202 := by decide

-- For any sorted list of 52 nonnegative counts with 41 zeros up front.
theorem middle (v : Fin 52 → Nat) (hz : ∀ i, i.val < 41 → v i = 0) :
    v 25 + v 26 = 0 := by rw [hz 25 (by decide), hz 26 (by decide)]

def row (i : Nat) : List Bool :=
  let p : Path := ⟨i.testBit 0,i.testBit 1,i.testBit 2,i.testBit 3,
                    i.testBit 4,i.testBit 5,i.testBit 6⟩
  [p.defect,p.intercept,p.detected,p.benign,p.rescued,p.administered,p.susceptible,
   caught p,residual p,signal p,flag p,recovery p,exposure p,injury p]
end Readback

def main : IO Unit := do
  IO.println "defect intercept detected benign rescued administered susceptible caught residual signal flag recovery exposure injury"
  for i in List.range 128 do
    IO.println (String.intercalate " " ((Readback.row i).map fun b => if b then "1" else "0"))

namespace Readback
-- Partial review of the 41 and 17 unflagged rounds. The endpoints are
-- attainable when each unreviewed round may independently be affected.
def feasible (lo hi x : Nat) := lo ≤ x ∧ x ≤ hi

theorem audit_certificate (a b c d : Nat) (ab : a ≤ b) (cd : c ≤ d) :
    (∀ x y, feasible a b x → feasible c d y → (11+x)*72 > (55+y)*52) ↔
      18*a > 517 + 13*d := by
  constructor
  · intro h
    exact (tipping a d).mp (h a d ⟨Nat.le_refl _, ab⟩ ⟨cd, Nat.le_refl _⟩)
  · intro h x y hx hy
    unfold feasible at hx hy
    omega

theorem rule_out (a b c d : Nat) (ab : a ≤ b) (cd : c ≤ d) :
    (∀ x y, feasible a b x → feasible c d y → (11+x)*72 ≤ (55+y)*52) ↔
      18*b ≤ 517 + 13*c := by
  constructor
  · intro h
    have k := h b c ⟨ab, Nat.le_refl _⟩ ⟨Nat.le_refl _, cd⟩
    omega
  · intro h x y hx hy
    unfold feasible at hx hy
    omega
end Readback
