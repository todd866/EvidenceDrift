namespace Mortuary
-- In the observed Gravettian support each zone maps to just one label.
inductive Zone where | west | southwest | centralWest | centralEast | south
inductive Group where | fournol | mixed | vestonice

def cluster : Zone → Group
 | .west | .southwest => .fournol
 | .centralWest => .mixed
 | .centralEast | .south => .vestonice

-- Any additive cluster contribution may be reassigned to region,
-- preserving fitted scores even if cluster coefficients change arbitrarily.
theorem transfer (r : Zone → Int) (g g' : Group → Int) :
    ∃ r' : Zone → Int, ∀ z, r z + g (cluster z) = r' z + g' (cluster z) := by
  refine ⟨fun z => r z + g (cluster z) - g' (cluster z), ?_⟩
  intro z
  exact (Int.sub_add_cancel _ _).symm
end Mortuary
