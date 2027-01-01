namespace OrbitVault

-- Partition into both labels, eye only, vault only and neither.
theorem bounds (both eye vault neither : Nat)
    (n : both + eye + vault + neither = 45)
    (a : both + eye = 43) (b : both + vault = 44) :
    42 ≤ both ∧ both ≤ 43 ∧ (both = 42 ↔ neither = 0) := by
  omega

theorem direct (both eye vault neither : Nat)
    (n : both + eye + vault + neither = 39)
    (a : both + eye = 38) (b : both + vault = 38) :
    37 ≤ both ∧ both ≤ 38 ∧ (both = 37 ↔ neither = 0) := by
  omega

end OrbitVault
