import Std

-- Hundredths of a point, allowing half a final displayed unit in either direction.
theorem rank309 (dl vl dobs vobs : Int)
    (a : 1335 ≤ dl ∧ dl ≤ 1345) (b : 1375 ≤ vl ∧ vl ≤ 1385)
    (c : 1635 ≤ dobs ∧ dobs ≤ 1645) (d : 1485 ≤ vobs ∧ vobs ≤ 1495) :
    dl-vl ≤ -30 ∧ 140 ≤ dobs-vobs := by omega

-- A shared placebo subtraction within an analysis cannot cause this reversal.
theorem common_control (drug comparator placebo : Int) :
    (drug-placebo)-(comparator-placebo)=drug-comparator := by omega
