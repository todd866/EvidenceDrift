import Std

namespace VisitChoice

-- Partition final remitters according to their repeated-rule classification.
theorem lower_bound (final both outside failed starters evaluated sustained : Nat)
    (partitioned : final = both + outside + failed)
    (successCap : both ≤ sustained)
    (missingCap : outside + evaluated ≤ starters) :
    final + evaluated - (sustained + starters) ≤ failed := by omega

example (both outside failed : Nat)
    (h : 586 = both + outside + failed)
    (hs : both ≤ 177)
    (hm : outside + 1852 ≤ 1951) : 310 ≤ failed := by
  exact lower_bound 586 both outside failed 1951 1852 177 h hs hm

end VisitChoice
