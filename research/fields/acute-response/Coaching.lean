namespace Coaching
-- Refit DerSimonian-Laird on the rounded 12-month figure.
-- Entries are d and full CI width in hundredths. 95% half-width = 1.96 SE.
def fit (xs : List (Nat × Nat)) : Rat × Rat :=
  let ps := xs.map fun (d,b) => ((d : Rat)/100, ((b : Rat)/392)^2)
  let sw := (ps.map fun p => 1 / p.2).sum
  let avg := (ps.map fun p => p.1 / p.2).sum / sw
  let q := (ps.map fun p => (p.1 - avg)^2 / p.2).sum
  let c := sw - (ps.map fun p => 1 / p.2^2).sum / sw
  let tau : Rat := max (0 : Rat) ((q + 1 - (xs.length : Rat)) / c)
  let w := (ps.map fun p => 1 / (p.2 + tau)).sum
  ((ps.map fun p => p.1 / (p.2 + tau)).sum / w, (196/100 : Rat)^2 / w)

def full := fit [(68,96),(40,88),(68,96),(9,44)]
def onceOnly := fit [(68,96),(40,88),(9,44)]

set_option maxRecDepth 4096
set_option maxHeartbeats 1000000
-- Compare squared means to squared half-widths, avoiding square roots.
theorem interval_shift :
    0 < full.1 ∧ full.2 < full.1^2 ∧
    0 < onceOnly.1 ∧ onceOnly.1^2 < onceOnly.2 := by decide +kernel
end Coaching
