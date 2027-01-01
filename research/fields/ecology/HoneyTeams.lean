-- People counted once on each reported trip. Mean size rounds to 3.0.
theorem crewSize (n : Nat) (lo : 295*109 ≤ 100*n) (hi : 100*n < 305*109) :
    322 ≤ n ∧ n ≤ 332 ∧ n ≠ 436 := by omega

-- Heights in thousandths of a point. One five-men bin mean or more
-- is credited to adult-only sales, out of six size-five trips.
theorem share (total adult : Nat) (upper : total ≤ 6*14032)
    (lower : 26957 ≤ adult) (ok : adult ≤ total) :
    100*(total-adult) < 68*total := by omega
