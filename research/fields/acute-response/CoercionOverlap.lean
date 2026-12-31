import Std

-- Eight cells, ordered by binary indicators for coercion, pressure, relief.
theorem overlap (a b c d e f g h n x y z : Nat)
    (total : a+b+c+d+e+f+g+h = n)
    (coercion : e+f+g+h = x) (pressure : c+d+g+h = y)
    (relief : b+d+f+h = z) :
    x+z ≤ n+f+h ∧ x+y+z ≤ 2*n+h := by omega

-- Counts in the higher insight stratum alone force at least 22 triple positives.
example (a b c d e f g h : Nat)
    (t : a+b+c+d+e+f+g+h = 83)
    (x : e+f+g+h = 58) (y : c+d+g+h = 73) (z : b+d+f+h = 57) :
    22 ≤ h := by omega

-- EUNOMIA. x and y are high scores in unmeasured eligible groups.
-- If the involuntary rate is no higher, at least 2490 more voluntary
-- patients must score high, even if no further involuntary patient does.
example (x y : Nat) (rev : (2051+y)*8071 ≤ (1070+x)*4651) :
    2490 ≤ x := by omega
