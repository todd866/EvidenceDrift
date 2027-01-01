namespace BachoSr

-- Units of 10^-7 in 87Sr/86Sr. A linear mixture has shift
-- span * change in uptake share, with shares in ten-thousandths.
theorem span_bound (span share : Nat) (h : share ≤ 10000)
    (obs : span * share = 1857 * 10000) : 1857 ≤ span := by
  have hh := Nat.mul_le_mul_left span h
  omega

theorem two_mixtures :
    2000 * 9285 = 1857 * 10000 ∧ 10000 * 1857 = 1857 * 10000 := by decide

theorem paired_changes :
    7094012 - 7092173 = 1839 ∧ 7094083 - 7092226 = 1857 ∧
    7092226 - 7092173 = 53 ∧ 7094083 - 7094012 = 71 := by decide

end BachoSr
