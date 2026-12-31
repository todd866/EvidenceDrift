import Std
namespace SdsRegistry

-- For an arm with m symptom outcomes and d disability outcomes, only
-- min(m,d) can be shared. Truncated subtraction keeps opposite gaps separate.
theorem outside (m d shared : Nat) (h : shared ≤ d) :
    m - d ≤ m - shared := by omega

-- a and b are sums of the social and family domain scores at two visits.
-- When the work score is absent throughout, a fixed substitution cancels.
theorem constantWork (a b w : Int) : (b+w)-(a+w) = b-a := by omega

-- In doubled units, filling work with the average of the other domains
-- scales a two-domain change by 3/2.
theorem averageWork (a b : Int) : (2*b+b)-(2*a+a) = 3*(b-a) := by omega

-- The same observed improvement of four points permits opposite changes
-- if there were a meaningful but unseen work value at both visits.
theorem different :
    (6+0:Int)-(10+10) < 0 ∧ (6+10:Int)-(10+0) > 0 := by decide
end SdsRegistry
