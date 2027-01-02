import Std

-- Calendar BP grows into the past. Even perfect abandonment and upper
-- deposit dates allow any positive duration without a construction bound.
theorem durationFree (burn upper life : Nat) (h : upper ≤ burn) (p : 0 < life) :
    ∃ start, upper ≤ burn ∧ burn < start ∧ start - burn = life := by
  exact ⟨burn + life, h, by omega, by omega⟩

-- Four nonoverlapping periods within the same window, sorted by start.
theorem packing (a b c d life span : Nat)
    (ab : a + life ≤ b) (bc : b + life ≤ c) (cd : c + life ≤ d)
    (last : d + life ≤ span) : 4 * life ≤ span := by omega

theorem overlapForced (a b c d : Nat) (ab : a + 32 ≤ b)
    (bc : b + 32 ≤ c) (cd : c + 32 ≤ d) : 125 < d + 32 := by omega

-- One total can represent many separately held claims.
theorem splitStock (stock claim : Nat) (h : claim ≤ stock) :
    claim + (stock - claim) = stock := by omega
