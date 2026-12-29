namespace TrialReach

-- A feasible assignment of n pairs earns a signed bonus d, at most
-- one point per pair in either direction. B bounds both group sizes'
-- minimum. Dummy assignments earn zero.
def score (B n : Nat) (d : Int) : Int :=
  (2 * (B : Int) + 1) * n + d

theorem cardinalityFirst {B m n : Nat} {d e : Int}
    (hm : m ≤ B) (hn : n ≤ B) (hd : d ≤ (m : Int))
    (he : -(n : Int) ≤ e) (hlt : m < n) :
    score B m d < score B n e := by
  have h : (m : Int) + 1 ≤ (n : Int) := by omega
  have step := Int.mul_le_mul_of_nonneg_left h (show 0 ≤ 2 * (B : Int) + 1 by omega)
  rw [Int.mul_add, Int.mul_one] at step
  unfold score
  omega

theorem secondaryOrder (B n : Nat) (d e : Int) :
    score B n d ≤ score B n e ↔ d ≤ e := by
  unfold score
  omega

-- For a fixed assignment, each newly reversed pair can erase two
-- units of excess. A uniform bound applies to every tied assignment.
theorem survivesReversals {wins losses lower flips : Nat}
    (h : losses + lower ≤ wins) (budget : 2 * flips < lower) :
    losses + flips < wins - flips := by omega


-- Each trial has at most one vote. The true number of trials with a
-- result actually used can lie anywhere between verified uses and hits.
-- For positive denominators this compares the two rates.
theorem robustUse {a b A B : Nat} (ha : a ≤ A) (hb : b ≤ B)
    (na nb : Nat) :
    (∀ x y : Nat, a ≤ x → x ≤ A → b ≤ y → y ≤ B → na * y < nb * x) ↔
      na * B < nb * a := by
  constructor
  · intro h
    exact h a B (Nat.le_refl a) ha hb (Nat.le_refl B)
  · intro h x y hx _ _ hy
    exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_left na hy)
      (Nat.lt_of_lt_of_le h (Nat.mul_le_mul_left nb hx))

end TrialReach
