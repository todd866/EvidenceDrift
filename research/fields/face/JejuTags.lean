-- All joint counts for C and the +45 G in the Tokyo panel.
theorem tokyoCap (k : Int) (lo : 0 ≤ k) (hi : k ≤ 10) :
    5 * (208*k - 17*10)^2 < 4 * (17*10*191*198) := by
  have cases : k=0 ∨ k=1 ∨ k=2 ∨ k=3 ∨ k=4 ∨ k=5 ∨
      k=6 ∨ k=7 ∨ k=8 ∨ k=9 ∨ k=10 := by omega
  rcases cases with h|h|h|h|h|h|h|h|h|h|h <;> subst k <;> decide

-- At least this many copies of C cannot also carry G.
theorem eastAsianGap (both other : Nat) (c : both + other = 74)
    (g : both ≤ 17) : 57 ≤ other := by omega
