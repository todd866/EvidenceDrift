namespace PHQ
-- Synthetic score histograms. A pair is (score, multiplicity).
abbrev Hist := List (Nat × Nat)
def size (h : Hist) := (h.map Prod.snd).sum
def total (h : Hist) := (h.map fun p => p.1*p.2).sum
structure Arm where
  n : Nat
  ml : Nat
  mu : Nat
  sl : Nat
  su : Nat
  low : Hist
  mid : Hist
  high : Hist

-- Summary bounds scaled by 100000, including rounding tolerance.
def fits (a : Arm) : Bool :=
  let h := a.low ++ a.mid ++ a.high
  let u := total h
  let v := (h.map fun p => p.1*p.1*p.2).sum
  let w := 100000^2 * (a.n*v - u*u)
  h.all (fun p => p.1 ≤ 27) &&
  decide (2 ≤ a.n ∧ size h = a.n ∧ size a.low = a.n/2 ∧ size a.high = a.n/2 ∧
    a.ml*a.n ≤ 100000*u ∧ 100000*u ≤ a.mu*a.n ∧
    a.sl^2*a.n*(a.n-1) ≤ w ∧ w ≤ a.su^2*a.n*(a.n-1))

def opposite (a b : Arm) : Bool :=
  fits a && fits b &&
  decide (total a.low * size b.high < total b.high * size a.low ∧
          total b.low * size a.high < total a.high * size b.low)

set_option maxRecDepth 8192
set_option maxHeartbeats 2000000
-- The companion script appends one kernel check per reversible half split.
end PHQ
