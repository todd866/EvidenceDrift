import Std
namespace Preference

-- Residuals are age minus exact mean in thousandths of a year.
def ss (xs : List Rat) := (xs.map fun x => x*x).sum

-- Centre the tangent at c. For the low group we also know x ≤ -d.
theorem low (xs : List Rat) (c d : Rat) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (h : ∀ x ∈ xs, x ≤ -d) :
    xs.length * (d*d + 2*c*d) + 2*c*xs.sum ≤ ss xs := by
  induction xs with
  | nil => simp [ss]; grind
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht := ih (fun x hx => h x (by simp [hx]))
    have h1 := Rat.mul_nonneg (show 0 ≤ -a - d by grind) (show 0 ≤ -a + d + 2*c by grind)
    simp only [ss, List.map_cons, List.sum_cons, List.length_cons, Rat.natCast_add] at *
    grind

theorem rest (xs : List Rat) (c : Rat) :
    2*c*xs.sum - xs.length*c*c ≤ ss xs := by
  induction xs with
  | nil => simp [ss]; grind
  | cons a xs ih =>
    have h1 : 0 ≤ (a-c)*(a-c) := by
      by_cases h : c ≤ a
      · exact Rat.mul_nonneg (by grind) (by grind)
      · have t := Rat.mul_nonneg (show 0 ≤ c-a by grind) (show 0 ≤ c-a by grind)
        grind
    simp only [ss, List.map_cons, List.sum_cons, List.length_cons, Rat.natCast_add] at *
    grind

theorem bound (xs ys : List Rat) (c d : Rat) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (h : ∀ x ∈ xs, x ≤ -d) (zero : xs.sum + ys.sum = 0) :
    xs.length * (d*d + 2*c*d) - ys.length*c*c ≤ ss xs + ss ys := by
  have l := low xs c d hc hd h
  have r := rest ys c
  have zz : ys.sum = -xs.sum := by grind
  rw [zz] at r
  grind

theorem surgery (xs ys : List Rat) (n : xs.length = 16) (m : ys.length = 25)
    (h : ∀ x ∈ xs, x ≤ -2950) (z : xs.sum + ys.sum = 0) :
    40 * 2065 * 2065 < ss xs + ss ys := by
  have b := bound xs ys 1888 2950 (by decide) (by decide) h z
  rw [n,m] at b
  grind

theorem conservative (xs ys : List Rat) (n : xs.length = 12) (m : ys.length = 44)
    (h : ∀ x ∈ xs, x ≤ -7350) (z : xs.sum + ys.sum = 0) :
    55 * 1765 * 1765 < ss xs + ss ys := by
  have b := bound xs ys 2005 7350 (by decide) (by decide) h z
  rw [n,m] at b
  grind

end Preference
