import Std

namespace BiopsyGate

-- a cancers automatically referred, b cancers facing the gate, c of b referred.
-- The whole-pathway sensitivity is (a+c)/(a+b) and the gate sensitivity is c/b.
theorem dilution (a b c : Nat) (h : c ≤ b) :
    (a+c)*b = c*(a+b) + a*(b-c) := by
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le h
  rw [hk, Nat.add_sub_cancel_left]
  simp only [Nat.mul_add, Nat.mul_comm, Nat.add_assoc, Nat.add_comm,
    Nat.add_left_comm]

-- For every positive m and b, m*b automatic referrals and zero gated
-- detections give whole sensitivity exactly m/(m+1).
theorem arbitrary (m b : Nat) (hm : 0 < m) (hb : 0 < b) :
    0 < m*b ∧ (m*b+0)*(m+1) = m*(m*b+b) ∧ 0 < b := by
  refine ⟨Nat.mul_pos hm hb, ?_, hb⟩
  rw [Nat.add_zero, Nat.mul_add, Nat.mul_one, Nat.mul_add m, Nat.mul_comm (m*b) m]

theorem recover (a detected c : Nat) (h : detected = a + c) :
    c = detected - a := by omega

theorem exampleCounts : (50+1)*4 = 1*54+50*3 ∧ 50*100 > 92*54 := by decide
#print axioms dilution
#print axioms arbitrary
end BiopsyGate
