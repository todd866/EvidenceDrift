import Std
-- Cost in fixed units. A closer encounter with harder onward travel
-- wins until the longer approach fits inside the harder onward budget.
theorem contact_switch (near far hard easy : Nat)
    (d : near < far) (h : easy < hard) :
    max near hard ≤ max far easy ↔ hard ≤ far := by omega

-- Minimizing over onward paths commutes with adding a fixed inbound cost.
theorem approach_min {Path : Type} (outgoing : Path → Nat) (incoming : Nat)
    (p : Path) (optimal : ∀ q, outgoing p ≤ outgoing q) :
    ∀ q, max incoming (outgoing p) ≤ max incoming (outgoing q) := by
  intro q
  have := optimal q
  omega

-- The two printed regressions share one input. Length in tenths of cm,
-- stature and mass in thousandths of cm and kg.
theorem footprint_line (len height mass : Int)
    (h : height = 73290 + 378*len) (m : mass = 3940 + 187*len) :
    378 * (mass - 3940) = 187 * (height - 73290) := by omega
