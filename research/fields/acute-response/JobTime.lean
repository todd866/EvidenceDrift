-- Units are 1/2000 to allow rounding of percentages to one decimal place.
-- Intersection constraints are max(0, a+b-N) <= joint <= min(a,b).
def Joint (a b both : Int) : Prop :=
  0 ≤ both ∧ both ≤ a ∧ both ≤ b ∧ a+b-2000 ≤ both

theorem oneVisit (work recovery ctrlRecovery joint ctrlJoint : Int)
    (w : work ≥ 1851) (r : recovery ≥ 523) (s : ctrlRecovery ≤ 355)
    (a : Joint work recovery joint) (b : ctrlJoint ≤ ctrlRecovery) :
    joint - ctrlJoint ≥ 19 := by
  unfold Joint at a
  omega

-- One extra follow-up requirement permits either ordering at the printed values.
theorem twoVisit :
    (Joint 1922 1852 1774 ∧ Joint 1774 524 298 ∧
     Joint 1802 1760 1760 ∧ Joint 1760 354 354 ∧ (298 : Int) < 354) ∧
    (Joint 1922 1852 1852 ∧ Joint 1852 524 524 ∧
     Joint 1802 1760 1562 ∧ Joint 1562 354 0 ∧ (524 : Int) > 0) := by
  unfold Joint
  decide
