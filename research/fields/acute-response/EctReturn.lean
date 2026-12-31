import Std

namespace EctReturn
-- x clinical responders who gave an observed answer other than endorsement.
-- y responders endorsing, z responders with no observed answer.
theorem lower (x y z : Nat) (total : x+y+z=50)
    (endorsed : y ≤ 28) (missing : z ≤ 16) : 6 ≤ x := by omega

theorem sharp (x : Nat) (lo : 6 ≤ x) (hi : x ≤ 20) :
    ∃ y z : Nat, x+y+z=50 ∧ y ≤ 28 ∧ z ≤ 16 := by
  exact ⟨28,22-x,by omega,by omega,by omega⟩

theorem repeatMajority (additional : Nat) :
    32 < 28+additional ↔ 5 ≤ additional := by omega
end EctReturn
