namespace LatentCounts

-- a exposed cases, b exposed noncases. Both rounding ties admitted.
def pair (e a b x y : Nat) : Prop :=
  0 < e ∧ e < 1147 ∧ a ≤ e ∧ 0 < b ∧ b < 1147-e ∧
  (2*x-1)*e*b ≤ 200*a*(1147-e) ∧ 200*a*(1147-e) ≤ (2*x+1)*e*b ∧
  (2*y-1)*e*(1147-e-b) ≤ 200*(e-a)*(1147-e) ∧
  200*(e-a)*(1147-e) ≤ (2*y+1)*e*(1147-e-b)

-- A common denominator reproduces all ten points. The four component
-- groups fit disjointly within the aggregate on both sides.
theorem witness :
    pair 108 29 387 72 117 ∧ pair 108 0 36 0 104 ∧
    pair 108 1 199 5 123 ∧ pair 108 2 49 39 103 ∧
    pair 108 2 90 21 107 ∧ 0+1+2+2 ≤ 29 ∧ 36+199+49+90 ≤ 387 := by
  unfold pair
  decide

-- An independent 22-event anchor rules out each of the three rows.
-- No group sizes, exposed counts or interval construction assumed here.
theorem impossible (a b : Nat) :
    ¬ pair 22 a b 5 123 ∧ ¬ pair 22 a b 39 103 ∧ ¬ pair 22 a b 21 107 := by
  unfold pair
  match a with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | _ + 9 => all_goals omega

theorem repaired :
    pair 22 6 428 72 117 ∧ pair 22 0 41 0 104 ∧
    pair 22 1 203 25 116 ∧ pair 22 2 47 218 95 ∧
    pair 22 2 86 119 98 := by
  unfold pair
  decide
end LatentCounts
