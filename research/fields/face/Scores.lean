import Std
namespace Scores
-- A specimen contributes three, one or zero agreeing pairs.
theorem triples (n same two different pairs : Nat)
    (total : same + two + different = n)
    (agree : 3 * same + two = pairs) :
    2 * same + n = pairs + different := by omega

-- At least two of the three pairwise scores are missing outside the common set.
theorem minimum_common (common onlyPair missing : Nat)
    (total : common + onlyPair + missing = 50)
    (obs : 3 * common + onlyPair = 136) : 43 ≤ common := by omega
end Scores
