import Std
namespace Bridge
-- Natural weights represent any rational mixture after clearing denominators.
def total : List (Nat × Nat) → Nat
 | [] => 0
 | (w, x) :: xs => w*x + total xs

def mass : List (Nat × Nat) → Nat
 | [] => 0
 | (w, _) :: xs => w + mass xs

theorem ceiling (xs : List (Nat × Nat)) (h : ∀ a ∈ xs, a.2 ≤ 11) :
    total xs ≤ mass xs * 11 := by
  induction xs with
  | nil => simp [total, mass]
  | cons a xs ih =>
    obtain ⟨w, x⟩ := a
    have hx : x ≤ 11 := h (w,x) (by simp)
    have tail := ih (fun a ha => h a (by simp [ha]))
    simp only [total, mass, Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left w hx) tail

-- Outward-rounded bounds covering both Skhul choices, in thousandths of mm.
theorem gap (early late : Int) (u : early ≤ 8552) (l : 4915 ≤ late) :
    early - late < 3640 := by omega
end Bridge
