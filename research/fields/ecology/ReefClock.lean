namespace ReefClock

-- Time increases into the past. Offsets and tolerance are in 100 years.
def linked (age tool err recyc delay : Int) : Prop :=
  ∃ actual r d : Int, age - err ≤ actual ∧ actual ≤ age + err ∧
    0 ≤ r ∧ r ≤ recyc ∧ 0 ≤ d ∧ d ≤ delay ∧ tool = actual - r + d

theorem span_bound {young old a b e r d : Int}
    (hy : linked young a e r d) (ho : linked old b e r d) :
    old - young ≤ b - a + 2 * e + r + d := by
  unfold linked at *
  omega

theorem common_limit {t r d : Int}
    (hy : linked 1181 t 10 r d) (ho : linked 1364 t 10 r d) :
    163 ≤ r + d := by
  have h := span_bound hy ho
  omega

theorem attainable (age : Int) (lo : 1181 ≤ age) (hi : age ≤ 1364) :
    linked age 1354 10 0 163 := by
  refine ⟨min (age + 10) 1354, 0, 1354 - min (age + 10) 1354, ?_⟩
  omega

end ReefClock
