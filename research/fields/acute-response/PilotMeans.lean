import Std
namespace PilotMeans
-- Assuming the diagnostic counts are sets of people within the ten admitted.
theorem overlap (both psychOnly medOnly neither : Nat)
    (total : both+psychOnly+medOnly+neither = 10)
    (psych : both+psychOnly=9) (med : both+medOnly=4) :
    3 ≤ both ∧ both ≤ 4 ∧ medOnly ≤ 1 := by omega

-- If the printed means refer to 20 randomised per arm, nearest hundredth.
def rounded (sum hundredths : Nat) : Prop :=
  (2*hundredths-1)*20 ≤ 200*sum ∧ 200*sum ≤ (2*hundredths+1)*20

theorem events (any medical psych substance : Nat)
    (a : rounded any 90) (m : rounded medical 20)
    (p : rounded psych 65) (s : rounded substance 5) :
    any = 18 ∧ medical = 4 ∧ psych = 13 ∧ substance = 1 ∧
    4*medical < any := by unfold rounded at *; omega

theorem direction (u v : Nat) (hu : u ≤ 2) (hv : v ≤ 3) :
    10+u > 4+v ∧ 9+u > 4+v := by omega
end PilotMeans
