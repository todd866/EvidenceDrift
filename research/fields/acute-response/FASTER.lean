namespace FASTER
-- Thousandths of an episode. Closed rounding envelopes, including ties.
-- a ≤ b ≤ c ≤ d ≤ e are the five acceptable losses in ascending order.
theorem split (a b c d e pp itt : Nat)
    (small : 195 ≤ a ∧ a ≤ 205) (med : c ≤ 1705)
    (large : d ≤ e ∧ e ≤ 2275)
    (avg : 5 * 1465 ≤ a + b + c + d + e)
    (ordered : b ≤ c ∧ c ≤ d)
    (perProtocol : pp ≤ 175) (randomised : 275 ≤ itt ∧ itt ≤ 285) :
    pp < a ∧ a < itt ∧ itt < b ∧ itt < c ∧ itt < d ∧ itt < e := by
  omega

-- Bound independent of individual identities.
theorem second (a b c d e : Nat)
    (ha : a ≤ 205) (hc : c ≤ 1705) (hd : d ≤ 2275) (he : e ≤ 2275)
    (avg : 7325 ≤ a + b + c + d + e) : 865 ≤ b := by omega
end FASTER
