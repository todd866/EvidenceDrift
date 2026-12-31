namespace Selection

-- m people reach transfer either way. i and j are their successes under
-- the two strategies. The remaining successes must fit outside the overlap.
def compatible (n s t x y m i j : Nat) : Prop :=
  s ≤ n ∧ t ≤ n ∧ m ≤ s ∧ m ≤ t ∧ s + t ≤ n + m ∧
  i ≤ m ∧ i ≤ x ∧ x + m ≤ s + i ∧
  j ≤ m ∧ j ≤ y ∧ y + m ≤ t + j

theorem limits {n s t x y m i j : Nat} (h : compatible n s t x y m i j) :
    max 0 (m + x - s) ≤ i ∧ i ≤ min m x ∧
    max 0 (m + y - t) ≤ j ∧ j ≤ min m y := by
  unfold compatible at h
  omega

-- Coupling by nesting the smaller success set inside the larger one.
theorem joint {n s t x y m i j : Nat} (h : compatible n s t x y m i j) :
    ∃ a b c d e f g k l : Nat,
      a+b+c = x ∧ d+e+f+x = s ∧ g+k+l+s = n ∧
      a+d+g = y ∧ b+e+k+y = t ∧ c+f+l+t = n ∧
      a+b+d+e = m ∧ a+b = i ∧ a+d = j := by
  unfold compatible at h
  refine ⟨min i j, i-min i j, x-i, j-min i j, m-max i j,
    s+i-(x+m), y-j, t+j-(y+m), n+m-(s+t), ?_⟩
  omega

-- Empirical proportions on a common scale of 330 * 331.
def star (m i j : Nat) := compatible 109230 90694 103290 45347 47190 m i j

theorem star_bounds {m i j : Nat} (h : star m i j) :
    84754 ≤ m ∧ j ≤ i + 7783 ∧ i ≤ j + 16693 := by
  unfold star compatible at h
  omega

theorem star_extremes :
    star 84754 39407 47190 ∧ star 84754 45347 28654 := by
  unfold star compatible
  omega

theorem monotone_bounds {i j : Nat} (h : star 90694 i j) :
    j ≤ i + 1843 ∧ i ≤ j + 10753 := by
  unfold star compatible at h
  omega

theorem monotone_extremes :
    star 90694 45347 47190 ∧ star 90694 45347 34594 := by
  unfold star compatible
  omega
end Selection
