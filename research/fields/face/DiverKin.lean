-- Within-role genotype counts for zero, one and two copies.
theorem copyDispersion (a b c : Nat) :
    (b + 4*c)*(a+b+c) = (b+2*c)*(b+2*c) + (a*b+4*a*c+b*c) := by
  grind
