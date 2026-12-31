-- The final visit sample lies inside the first-event cohort.
-- Every first event falls into one of three disjoint categories.
namespace VisitStatus

theorem earlierOnlyBound (ever current earlierOnly missingEver missing : Nat)
    (partition : ever = current + earlierOnly + missingEver)
    (capacity : missingEver ≤ missing) :
    ever - current - missing ≤ earlierOnly ∧ earlierOnly ≤ ever - current := by
  omega

theorem remission (g c gm cm : Nat)
    (guided : 63 = 47 + g + gm) (standard : 52 = 42 + c + cm)
    (mg : gm ≤ 69 - 64) (mc : cm ≤ 73 - 67) :
    11 ≤ g ∧ g ≤ 16 ∧ 4 ≤ c ∧ c ≤ 10 := by
  omega

end VisitStatus
