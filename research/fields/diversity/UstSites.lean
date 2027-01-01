namespace UstSites
-- In a distance bin, changing both diploid allele counts x,y to
-- 2-x and 2-y preserves the centred product numerator.
theorem flip (n a b xy : Int) :
    n * (4*n - 2*a - 2*b + xy) - (2*n - a)*(2*n - b) = n*xy - a*b := by
  simp only [Int.mul_sub, Int.mul_add,
    Int.mul_comm, Int.mul_left_comm]
  simp only [show (2:Int)*2 = 4 from rfl]
  omega
end UstSites
