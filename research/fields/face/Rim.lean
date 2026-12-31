-- Distances along a fixed path expressed in common integer units.
-- The other facial surfaces stay fixed. Larger values contact earlier.
def boneFirst (brow other eye : Int) : Prop := max brow other > eye

theorem crossing_requires_brow (old new other eye : Int)
    (was : ¬boneFirst old other eye) (now : boneFirst new other eye) :
    old ≤ eye ∧ other ≤ eye ∧ eye < new := by
  unfold boneFirst at *
  omega

theorem same_order (brow other eye : Int) :
    boneFirst (brow+4) other eye → boneFirst brow other (eye-4) := by
  unfold boneFirst
  omega
