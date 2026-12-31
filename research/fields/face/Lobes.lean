import Std
namespace Lobes

-- Fixed point contact coordinates, with positive direction into the face.
-- If adding a lobe can only advance arrest, any extra compression is
-- bounded by how much earlier the eye itself is reached.
theorem onset (stop stop' eye eye' : Int)
    (arrest : stop' ≤ stop) (sooner : eye' ≤ eye) :
    max 0 (stop' - eye') - max 0 (stop - eye) ≤ eye - eye' := by
  omega

-- Switching orientation can change magnitudes even when the set
-- of paths with compression grows by inclusion.
theorem inclusion (both fresh lost neither : Nat)
    (total : both + fresh + lost + neither = 126)
    (horizontal : both + lost = 60) (vertical : both + fresh = 90)
    (noneLost : lost = 0) : fresh = 30 ∧ neither = 36 := by omega
end Lobes
