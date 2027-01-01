namespace Sdg
-- Calendar BP. Rounded 95.4% ranges in Peng S2 and Hajdinjak S1.1.
theorem gap (charcoal bone : Nat) (c : 41854 ≤ charcoal) (b : bone ≤ 40850) :
    bone + 1004 ≤ charcoal := by omega

theorem overlap (t : Nat) (lo : 39843 ≤ t) (hi : t ≤ 40850) :
    (38070 ≤ t ∧ t ≤ 40850) ∧ (39843 ≤ t ∧ t ≤ 42564) := by omega
end Sdg
