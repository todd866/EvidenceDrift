import Std
namespace ScoreGap

-- N patients, E events and P distinct affected patients. Each affected
-- patient accounts for at least one event, including in the omitted group.
def extendsRow (n e p N E P : Nat) : Prop :=
  ∃ a b c : Nat, n + a = N ∧ e + b = E ∧ p + c = P ∧ c ≤ a ∧ c ≤ b

theorem ceiling {n e p N E P : Nat} (h : extendsRow n e p N E P) :
    P ≤ p + min (N - n) (E - e) := by
  obtain ⟨a,b,c,h⟩ := h
  omega

theorem impossible :
    ¬ extendsRow 697 129 103 723 139 123 ∧
    ¬ extendsRow 706 128 100 723 139 123 ∧
    ¬ extendsRow 689 123 98 723 139 123 := by
  unfold extendsRow
  omega

theorem pce {P E : Nat} (h : extendsRow 706 128 100 723 E P) :
    P ≤ 117 ∧ (E = 139 → P ≤ 111) := by
  have := ceiling h
  omega

-- The observed/predicted ratio cannot round to 1.68 when the numerator
-- and denominator round to 27 and 19 in the same units.
theorem ratio (a b scale : Nat) (pos : 0 < scale)
    (ha : 2*a ≤ 55*scale) (hb : 37*scale ≤ 2*b) : 200*a < 335*b := by
  omega
#print axioms ceiling
#print axioms impossible
#print axioms pce
#print axioms ratio
end ScoreGap
