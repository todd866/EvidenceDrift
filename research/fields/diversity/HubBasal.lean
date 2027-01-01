namespace HubBasal

-- U values in millionths. d is the common positive denominator.
-- First bound follows from a Natufian estimate <= .52.
-- Second follows from a Ganj estimate >= .42.
theorem baseline_bound (u n g d : Int)
    (hn : n ≤ 462327) (hg : 471157 ≤ g)
    (a : 100 * (u - n) ≤ 52 * d)
    (b : 42 * d ≤ 100 * (u - g)) :
    508243 ≤ u := by omega

theorem outside_range (u n g d : Int)
    (hn : n ≤ 462327) (hg : 471157 ≤ g)
    (a : 100 * (u - n) ≤ 52 * d)
    (b : 42 * d ≤ 100 * (u - g))
    (h : u ≤ 485425) : False := by
  have bound := baseline_bound u n g d hn hg a b
  omega

end HubBasal
