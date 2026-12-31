import Std
namespace Crest

-- At fixed sample size and number of G copies, the score formed from
-- the three rounded means in hundredths still depends on GG count.
theorem dosage (aa ag gg : Nat) (size : aa+ag+gg=51)
    (copies : ag+2*gg=36) :
    gg ≤ 18 ∧ 271*aa + 247*ag + 296*gg = 12957 + 73*gg := by omega

-- Coordinates in thousandths. Each bound allows half a last place
-- inclusive. With two observations the mean is the midpoint.
theorem midpoint (lo hi m : Int) (a : 2305 ≤ lo)
    (b : 2995 ≤ hi) (c : m ≤ 2555) : lo + hi ≠ 2*m := by omega

-- Orthographic frontal projection discards depth for every landmark.
def front (v : Int × Int × Int) := (v.1, v.2.1)
theorem projection (x y z w : Int) (different : z ≠ w) :
    front (x,y,z) = front (x,y,w) ∧ (x,y,z) ≠ (x,y,w) := by
  simp [front,different]
end Crest
