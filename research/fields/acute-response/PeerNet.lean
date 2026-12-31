import Std
namespace PeerNet

-- Standardise two observed risks to the common product denominator.
-- Counts are masses, NOT observed patient pairs. Both joint tables
-- preserve the same two event risks. Columns: both, prevented, induced, neither.
def fits (b p i n : Nat) : Prop :=
  b+p = 83*218 ∧ b+i = 64*216 ∧ b+p+i+n = 218*216

theorem sharp (b p i n : Nat) (h : fits b p i n) :
    p = i + 4270 ∧ i ≤ 13824 ∧ p ≤ 18094 := by
  unfold fits at h
  omega

theorem possible (i : Nat) (bound : i ≤ 13824) :
    fits (13824-i) (4270+i) i (28994-i) := by
  unfold fits
  omega

-- Cost contrast with a common stratum mix and flat fee.
theorem saving (complete incomplete : Nat) :
    (3010+537)*complete + (8928+537)*incomplete <
    4801*complete + 8617*incomplete ↔
    2102*incomplete < 1254*(complete+incomplete) := by omega
end PeerNet
