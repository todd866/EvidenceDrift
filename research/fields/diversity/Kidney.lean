import Std
namespace Kidney

-- Exact integer arithmetic, drawing n genes from the effective universe.
def bin (n : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => bin n k * (n-k) / (k+1)

def firstThree (n K : Nat) : Nat :=
  bin (16798-K) n + K * bin (16798-K) (n-1) +
  bin K 2 * bin (16798-K) (n-2)

def hitThree (K : Nat) := bin 16798 71 - firstThree 71 K
def hitTwo (K : Nat) :=
  bin 16798 70 - (bin (16798-K) 70 + K * bin (16798-K) 69)

set_option maxRecDepth 4096
set_option maxHeartbeats 1500000
theorem strongest : 2856 * bin 16798 71 < 1000000 * hitThree 67 ∧
    1000000 * hitThree 67 < 2857 * bin 16798 71 := by decide +kernel

-- After deleting one shared hit the categories of sizes 81 and 98
-- fall on opposite sides of the nominal 5 percent threshold.
theorem afterDeletion : 20 * hitTwo 81 < bin 16798 70 ∧
    bin 16798 70 < 20 * hitTwo 98 := by decide +kernel
end Kidney
