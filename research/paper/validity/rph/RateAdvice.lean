namespace RateAdvice

-- For positive denominators, compare rates by cross multiplication.
theorem condition (deliveries intended transfers : Nat) (positive : 0 < deliveries) :
    deliveries * intended > deliveries * transfers ↔ intended > transfers := by
  exact Nat.mul_lt_mul_left positive

-- p in tenths of a percent. Include both endpoints to allow either tie rule.
def Compatible (d n p : Nat) : Prop :=
  2000*d ≤ (2*p+1)*n ∧ 2*p*n ≤ 2000*d+n

theorem national_counterexample :
    ∃ d, Compatible d 62780 497 ∧ Compatible d 63474 491 ∧
      d*62780 < d*63474 := by
  exact ⟨31180, by unfold Compatible; decide⟩

theorem robust_to_rounding (d e : Nat)
    (i : Compatible d 62780 497) (t : Compatible e 63474 491) :
    e * 62780 < d * 63474 := by
  unfold Compatible at *
  omega

end RateAdvice
