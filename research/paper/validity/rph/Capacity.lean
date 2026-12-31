/- Dutch external validation. Inclusive rounding accommodates ties.
   Prefix expresses selection by one ranking, without manual exceptions. -/
namespace Capacity

def Rate (k n tenths : Nat) : Prop :=
  (2*tenths-1)*n ≤ 2000*k ∧ 2000*k ≤ (2*tenths+1)*n

-- If fewer patients are sent, both counts can only fall.
def Nested (tp fp x y : Nat) : Prop :=
  (tp ≤ x ∧ fp ≤ y) ∨ (x ≤ tp ∧ y ≤ fp)

theorem volume (t4 f4 t5 f5 x y : Nat)
    (a : Rate t4 920 697) (b : Rate f4 28817 159)
    (c : Rate t5 920 637) (d : Rate f5 28817 117)
    (lo : Nested t5 f5 x y) (hi : Nested t4 f4 x y)
    (budget : x+y = 4510) :
    586 ≤ x ∧ x ≤ 641 ∧ 7 ≤ 648-x ∧ 648-x ≤ 62 := by
  unfold Rate Nested at *
  omega

-- Any score prefix matching the 648 severe transports must strictly
-- contain the 4% prefix. This is a necessary volume, not a sufficient one.
theorem matchVolume (t f x y : Nat) (a : Rate t 920 697)
    (b : Rate f 28817 159) (h : Nested t f x y) (matchCount : 648 ≤ x) :
    5216 ≤ x+y := by
  unfold Rate Nested at *
  omega

-- An opposite direction in the development cohort, conditional on the printed volume.
theorem development (t f x y : Nat) (a : Rate t 1238 728)
    (b : Rate f 49763 146) (h : Nested t f x y) (budget : x+y = 13246) :
    901 ≤ x := by
  unfold Rate Nested at *
  omega

-- The validation 1.5% row is inconsistent with a single confusion matrix.
theorem negativePredictive (t f : Nat) (a : Rate t 920 843)
    (b : Rate f 28817 332) : ¬Rate (28817-f) (29737-t-f) 992 := by
  unfold Rate at *
  omega

end Capacity
