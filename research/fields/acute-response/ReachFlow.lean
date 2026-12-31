namespace ReachFlow

-- Each correction swaps one selected person out for another.
-- kA and kB count replacements, not both sides of the symmetric difference.
theorem localBound (a b kA kB removedA addedA removedB addedB : Nat)
    (gain : b = a + 5) (rA : removedA ≤ kA) (iA : addedA ≤ kA)
    (rB : removedB ≤ kB) (iB : addedB ≤ kB)
    (canA : removedA ≤ a) (canB : removedB ≤ b) :
    let x := a - removedA + addedA
    let y := b - removedB + addedB
    y ≤ x + 5 + kA + kB ∧ (kA + kB ≤ 4 → x < y) ∧ (kA + kB ≤ 5 → x ≤ y) ∧
    (y < x → 6 ≤ kA + kB) := by
  dsimp
  omega

-- Six changes across the two lists can attain a strict reversal.
theorem witness : 78 + 5 = 83 ∧ 83 - 3 < 78 + 3 := by decide

-- GAO Figure 3 and note 24. List appearances and people are different units.
theorem records : 98814 + 252420 = 351234 ∧
    69450 + 29364 = 98814 ∧ 64978 + 29364 = 94342 ∧
    69450 + 5438 = 74888 := by decide
end ReachFlow
