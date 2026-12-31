import Std
namespace Beads

-- Sums in hundredths of a millimetre. Check each region against
-- a separator of 6.90 mm in I and 5.75 mm in III.
def above (v : Nat × Nat) (k : Nat) : Bool := k*v.2 < v.1
def below (v : Nat × Nat) (k : Nat) : Bool := v.1 < k*v.2

theorem early :
    [(9008,13),(7530,10),(811,1),(855,1)].all (above · 690) = true ∧
    [(572,1),(8200,12),(568,1)].all (below · 690) = true := by decide

theorem late :
    [(5394,9),(5314,7),(10591,15),(1890,3),(3645,5)].all (above · 575) = true ∧
    [(3326,9),(2510,5),(8119,17),(550,1)].all (below · 575) = true := by decide

theorem closest : 0 < 9008*12 - 8200*13 ∧
    9008*12 - 8200*13 < 10*12*13 := by decide
end Beads
