namespace MedicationMix
-- A two-arm trial randomizes the add-on, not the background drug.
-- Each row contains successes per 100 with and without medication.
structure Row where
  onDrug : Nat
  offDrug : Nat

def ok (r : Row) := r.onDrug ≤ 100 ∧ r.offDrug ≤ 100
def total (r : Row) := r.onDrug + r.offDrug
def synergy (base added : Row) :=
  added.onDrug + base.offDrug > base.onDrug + added.offDrug

-- With exactly half on medication and baseline 40% in each stratum,
-- any interior average for the added arm allows opposite interactions.
theorem opposite (m : Nat) (lo : 0 < m) (hi : m < 100) :
    ∃ a b : Row, ok a ∧ ok b ∧ total a = 2*m ∧ total b = 2*m ∧
    synergy ⟨40,40⟩ a ∧ synergy b ⟨40,40⟩ := by
  refine ⟨⟨m+1,m-1⟩,⟨m-1,m+1⟩,?_⟩
  unfold ok total synergy
  simp only
  omega
end MedicationMix
