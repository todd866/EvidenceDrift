-- Integer counts among people with the same burial and childhood record.
-- Only this record is observed. Later adult journeys are latent.
structure Community where
  stayed : Nat
  travelled : Nat
  lost : Nat

def panel (c : Community) := c.stayed + c.travelled

theorem any_adult_count (n k missing : Nat) (feasible : k ≤ n) :
    ∃ c : Community, panel c = n ∧ c.travelled = k ∧ c.lost = missing := by
  exact ⟨⟨n-k, k, missing⟩, Nat.sub_add_cancel feasible, rfl, rfl⟩

-- Under a two-source match rule with no other constraints, any subset
-- of the six dual matches can be assigned to the second region.
theorem two_source_range (second : Nat) (cap : second ≤ 6) :
    ∃ first : Nat, first + second = 11 ∧ 5 ≤ first := by
  exact ⟨11-second, by omega⟩
