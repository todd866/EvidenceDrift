-- Positive sign is monitored minus unmonitored. The integers scale out
-- the denominators 106*153 and 18*183, respectively.
namespace Promdep
def contrast (i c a b : Nat) : Int :=
  (i:Int) * ((a:Int)*153 - (174-(a:Int))*106) * (18*183) +
  (c:Int) * ((112-(b:Int))*183 - (b:Int)*18) * (106*153)

theorem reversal (i c : Nat) (h : 0 < i+c) :
    71*183 > 102*106 ∧ (71+10)*(153+183) > (103+102)*(106+18) ∧
    contrast i c 71 102 < 0 := by
  unfold contrast
  omega

theorem contactDirection (i c : Nat) (h : 0 < i+c) :
    0 < (i:Int) * (48*153 - (42:Int)*106) * (18*183) +
        (c:Int) * (11*183 - (57:Int)*18) * (106*153) := by
  omega
end Promdep
#print axioms Promdep.reversal
#print axioms Promdep.contactDirection

namespace Promdep
-- Scaled population 259*201. Follow-up recording under control vs package
-- is (1,1) for 4662 units, (0,1) for 16644, (0,0) for 30753.
-- Outcomes in the first and last groups are held invariant.
structure Switch where
  neither : Nat
  scoreOnly : Nat
  packageWithoutScore : Nat
  both : Nat

def feasible (s : Switch) : Prop :=
  s.neither ≤ 16644 ∧ s.scoreOnly ≤ 16644 ∧
  s.packageWithoutScore ≤ 16644 ∧ s.both ≤ 16644

def matchesRx (s : Switch) : Prop :=
  103*201 + s.neither = 102*259 ∧ 10*259 + s.both = 71*201

-- All possible numbers prescribed if the rest of the package is held
-- fixed and the follow-up score is removed fit the observed tables.
theorem freeCell (k : Nat) (hk : k ≤ 16644) :
    ∃ s, feasible s ∧ matchesRx s ∧ s.packageWithoutScore = k := by
  refine ⟨⟨5715,5715,k,11681⟩, ?_, ?_, rfl⟩
  · change 5715 ≤ 16644 ∧ 5715 ≤ 16644 ∧ k ≤ 16644 ∧ 11681 ≤ 16644
    omega
  · change 103*201 + 5715 = 102*259 ∧ 10*259 + 11681 = 71*201
    omega

theorem identifiedDiagonal (s : Switch) (h : matchesRx s) :
    s.neither = 5715 ∧ s.both = 11681 := by
  unfold matchesRx at h
  omega
end Promdep
