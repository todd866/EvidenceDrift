namespace MortalityModel

-- A symmetric interval on the log scale has multiplicative half-width
-- sqrt(U/L). Its upper end at ratio m lies below 1 iff m^2 * U < L.
-- All printed ratios and limits are in units of 1/2000. Scaling by
-- all endpoints by a common factor preserves these homogeneous inequalities.
-- The worst corner for a ratio below one is the widest half-width.
theorem shiftedEstimate :
    1349 * 1349 * 2113 < 1003 * 2000 * 2000 := by decide
theorem shiftedPrecision :
    2000 * 2000 * 953 < 1455 * 1455 * 1909 := by decide

-- Monotonicity makes the extreme-corner calculations sufficient.
theorem boxBelow (m u l mh uh ll d : Nat)
    (hm : m ≤ mh) (hu : u ≤ uh) (hl : ll ≤ l)
    (h : mh * mh * uh < ll * d * d) :
    m * m * u < l * d * d := by
  exact Nat.lt_of_le_of_lt (Nat.mul_le_mul (Nat.mul_le_mul hm hm) hu)
    (Nat.lt_of_lt_of_le h (Nat.mul_le_mul_right d (Nat.mul_le_mul_right d hl)))

theorem boxAbove (m u l ml ul lh d : Nat)
    (hm : ml ≤ m) (hu : ul ≤ u) (hl : l ≤ lh)
    (h : lh * d * d < ml * ml * ul) :
    l * d * d < m * m * u := by
  exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_right d (Nat.mul_le_mul_right d hl))
    (Nat.lt_of_lt_of_le h (Nat.mul_le_mul (Nat.mul_le_mul hm hm) hu))

theorem scaleThree (a b c x y z k : Nat) (hk : 0 < k)
    (cmp : a * b * c < x * y * z) :
    (a*k) * (b*k) * (c*k) < (x*k) * (y*k) * (z*k) := by
  have pr := Nat.mul_lt_mul_of_pos_right cmp (Nat.mul_pos (Nat.mul_pos hk hk) hk)
  simpa only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using pr

theorem swapEstimate (m u l k : Nat) (hk : 0 < k)
    (hm : m ≤ 1349*k) (hu : u ≤ 2113*k) (hl : 1003*k ≤ l) :
    m * m * u < l * (2000*k) * (2000*k) :=
  boxBelow _ _ _ _ _ _ _ hm hu hl (scaleThree _ _ _ _ _ _ _ hk shiftedEstimate)

theorem swapPrecision (m u l k : Nat) (hk : 0 < k)
    (hm : 1455*k ≤ m) (hu : 1909*k ≤ u) (hl : l ≤ 953*k) :
    l * (2000*k) * (2000*k) < m * m * u :=
  boxAbove _ _ _ _ _ _ _ hm hu hl (scaleThree _ _ _ _ _ _ _ hk shiftedPrecision)

end MortalityModel

namespace MortalityModel

-- SCORED. Integer units of 1/200 allow a half-unit of rounding
-- around each published hundredth. Check both crossed intervals.
theorem scoredNewCentre (m u l k : Nat) (hk : 0 < k)
    (hm : m ≤ 125*k) (hu : u ≤ 217*k) (hl : 91*k ≤ l) :
    m * m * u < l * (200*k) * (200*k) :=
  boxBelow _ _ _ _ _ _ _ hm hu hl (scaleThree 125 125 217 91 200 200 k hk (by decide))

theorem scoredNewPrecision (m u l k : Nat) (hk : 0 < k)
    (hm : m ≤ 143*k) (hu : u ≤ 165*k) (hl : 95*k ≤ l) :
    m * m * u < l * (200*k) * (200*k) :=
  boxBelow _ _ _ _ _ _ _ hm hu hl (scaleThree 143 143 165 95 200 200 k hk (by decide))

end MortalityModel
