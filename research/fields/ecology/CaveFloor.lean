namespace CaveFloor
-- Density times excavated litres, in the printed units.
def east := 95 * 4810 + 518 * 4255 + 548 * 2789
def northeast := 746 * 3867 + 172 * 2633
theorem ordering :
    east * 918 < northeast * 1161 ∧
    east * (918 + 47) > (northeast + 47 * 33) * 1161 := by decide

-- Add a volume v at the western density of 33. At whole litres the
-- northeastern average first falls below the eastern one at eight.
theorem crossing (v : Nat) :
    east * (918 + v) > (northeast + v * 33) * 1161 ↔ 8 ≤ v := by
  unfold east northeast
  omega
end CaveFloor
