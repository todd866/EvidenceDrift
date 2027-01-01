import Std
-- Subtraction of chromosome-specific sums must precede centering.
-- Recover the unnormalised covariance numerator n*sum(xy)-sum(x)*sum(y).
theorem recover_cov_numerator (n xy x y dn dxy dx dy : Int) :
    ((n + dn) - dn) * ((xy + dxy) - dxy) -
    ((x + dx) - dx) * ((y + dy) - dy) = n * xy - x * y := by
  simp
