import Std
namespace Corridors
-- A fixed camp must clear the highest sea. Distance to the sea
-- cannot increase as connected water expands. Heights are scaled integers.
theorem extremes (levels : List Int) (lo hi z r : Int) (d : Int → Int)
    (low : lo ∈ levels) (high : hi ∈ levels)
    (bounds : ∀ h ∈ levels, lo ≤ h ∧ h ≤ hi)
    (nearer : ∀ x y, x ≤ y → d y ≤ d x) :
    (∀ h ∈ levels, h < z ∧ d h ≤ r) ↔ hi < z ∧ d lo ≤ r := by
  constructor
  · intro a
    exact ⟨(a hi high).1, (a lo low).2⟩
  · intro a h mem
    have b := bounds h mem
    have c := nearer lo h b.1
    omega

-- S and D are always-eligible area on the whole map and on land today.
-- A and B are corresponding ever-eligible areas. Arbitrary common units.
theorem reversal (S D A B : Nat) (a : 0 < A) (b : 0 < B)
    (all : 100*S ≤ 4*A) (dry : 9*B ≤ 100*D) :
    11*S < A-S ∧ B-D < 11*D := by omega
end Corridors
