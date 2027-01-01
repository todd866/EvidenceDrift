-- Conditional on the common denominator and rounding in the note.
theorem surface_counts (teeth digested cut burned : Nat)
    (ht : 91 * 504 ≤ 2000 * teeth ∧ 2000 * teeth < 93 * 504)
    (hd : 63 * 504 ≤ 2000 * digested ∧ 2000 * digested < 65 * 504)
    (hc : 3 * 504 ≤ 2000 * cut ∧ 2000 * cut < 5 * 504)
    (hb : 47 * 504 ≤ 2000 * burned ∧ 2000 * burned < 49 * 504) :
    teeth = 23 ∧ digested = 16 ∧ cut = 1 ∧ burned = 12 := by
  omega

-- Within each pair, the two categories may overlap arbitrarily.
theorem shared_items (bothAnimal bothHuman shared : Nat)
    (ha : bothAnimal ≤ 16) (hh : bothHuman ≤ 1)
    (hs : shared ≤ 13 - bothHuman) :
    23 ≤ 39 - bothAnimal ∧ 39 - bothAnimal ≤ 39 ∧
    12 ≤ 13 - bothHuman ∧ 13 - bothHuman ≤ 13 ∧
    10 ≤ 39 - bothAnimal - shared := by
  omega
