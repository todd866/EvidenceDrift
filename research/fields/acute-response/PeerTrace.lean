import Std
namespace PeerTrace

-- F in thousandths. Compare partial eta² to the upper rounding edge .0245.
theorem integration (f : Nat) (lo : 12125 ≤ f) :
    10000*(3*f) > 245*(3*f+491000) := by omega

-- Two distributions of percent improvement, ten people per group.
-- Control has five at 20 and five at zero. Treat >=20 as response.
-- Both alternative arms improve by 20 on average versus control's 10.
def total (responders score : Nat) := responders * score
theorem opposite :
    total 5 20 = 100 ∧ total 10 20 = 200 ∧ total 2 100 = 200 ∧
    10 > 5 ∧ 2 < 5 := by decide

-- Every response count from 2 through 10 is possible with a 200-point
-- total: give each responder 20 and distribute the remainder up to 100.
theorem attainable (r : Nat) (a : 2 ≤ r) (b : r ≤ 10) :
    ∃ extra : Nat, 20*r + extra = 200 ∧ extra ≤ 80*r := by
  exact ⟨200-20*r, by omega⟩
end PeerTrace
