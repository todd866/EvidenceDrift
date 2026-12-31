import Std

namespace AdmissionFlows
-- For difference nine, continuity-corrected chi-square is 64 / d.
-- Round to 0.96 at two places and solve the integer constraints.
theorem positive (gain loss : Nat) (net : 117 + gain = 108 + loss)
    (lo : 191 * (gain+loss) ≤ 12800) (hi : 12800 < 193 * (gain+loss)) :
    gain = 29 ∧ loss = 38 := by omega

theorem separate (same changed unknown : Nat) (total : same+changed+unknown = 67)
    (bounded : changed ≤ 42) (missing : unknown ≤ 9) : 16 ≤ same := by omega
end AdmissionFlows
