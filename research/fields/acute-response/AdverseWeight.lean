import Std

namespace AdverseWeightBound

def adverseTerm (R d : Int) : Int :=
  if d < 0 then R * d else d

def adverseWeight (m R d : Int) : Int :=
  if d < 0 then R * m else m

theorem term_ge_adverse (m R w d : Int) (hlo : m ≤ w) (hhi : w ≤ R * m) :
    m * adverseTerm R d ≤ w * d :=
  if hd : d < 0 then by
    rw [adverseTerm, ite_eq_left hd]
    have h : 0 ≤ (R * m - w) * (-d) := Int.mul_nonneg (by omega) (by omega)
    rw [Int.sub_mul, Int.mul_neg, Int.mul_neg, Int.mul_comm R m, Int.mul_assoc m R d] at h
    omega
  else by
    rw [adverseTerm, ite_eq_right hd]
    have h : 0 ≤ (w - m) * d := Int.mul_nonneg (by omega) (by omega)
    rw [Int.sub_mul] at h
    omega

theorem weighted_dot_ge_adverse
    (d1 d2 d3 d4 a b c d m R : Int)
    (ha : m ≤ a ∧ a ≤ R * m)
    (hb : m ≤ b ∧ b ≤ R * m)
    (hc : m ≤ c ∧ c ≤ R * m)
    (hd : m ≤ d ∧ d ≤ R * m) :
    m * (adverseTerm R d1 + adverseTerm R d2 + adverseTerm R d3 + adverseTerm R d4) ≤
      a * d1 + b * d2 + c * d3 + d * d4 := by
  have h1 := term_ge_adverse m R a d1 ha.1 ha.2
  have h2 := term_ge_adverse m R b d2 hb.1 hb.2
  have h3 := term_ge_adverse m R c d3 hc.1 hc.2
  have h4 := term_ge_adverse m R d d4 hd.1 hd.2
  rw [Int.mul_add, Int.mul_add, Int.mul_add]
  omega

theorem weighted_dot_pos
    (d1 d2 d3 d4 a b c d m R : Int)
    (hm : 0 < m) (_hR : 1 ≤ R)
    (ha : m ≤ a ∧ a ≤ R * m)
    (hb : m ≤ b ∧ b ≤ R * m)
    (hc : m ≤ c ∧ c ≤ R * m)
    (hd : m ≤ d ∧ d ≤ R * m)
    (hsum :
      (if d1 < 0 then R * d1 else d1) +
      (if d2 < 0 then R * d2 else d2) +
      (if d3 < 0 then R * d3 else d3) +
      (if d4 < 0 then R * d4 else d4) > 0) :
    a * d1 + b * d2 + c * d3 + d * d4 > 0 := by
  have hbound := weighted_dot_ge_adverse d1 d2 d3 d4 a b c d m R ha hb hc hd
  have hsum' :
      0 < adverseTerm R d1 + adverseTerm R d2 + adverseTerm R d3 + adverseTerm R d4 := hsum
  have hpos :
      0 < m * (adverseTerm R d1 + adverseTerm R d2 + adverseTerm R d3 + adverseTerm R d4) :=
    Int.mul_pos hm hsum'
  omega

theorem adverseWeight_mem (m R d : Int) (hm : 0 < m) (hR : 1 ≤ R) :
    m ≤ adverseWeight m R d ∧ adverseWeight m R d ≤ R * m := by
  have hmR : m ≤ R * m := by
    have h : 0 ≤ (R - 1) * m := Int.mul_nonneg (by omega) (by omega)
    rw [Int.sub_mul, Int.one_mul] at h
    omega
  if hd : d < 0 then
    rw [adverseWeight, ite_eq_left hd]
    exact ⟨hmR, by omega⟩
  else
    rw [adverseWeight, ite_eq_right hd]
    exact ⟨by omega, hmR⟩

theorem adverseWeight_mul (m R d : Int) :
    adverseWeight m R d * d = m * adverseTerm R d :=
  if hd : d < 0 then by
    rw [adverseWeight, adverseTerm, ite_eq_left hd, ite_eq_left hd, Int.mul_comm R m, Int.mul_assoc m R d]
  else by
    rw [adverseWeight, adverseTerm, ite_eq_right hd, ite_eq_right hd]

theorem adverse_endpoints_attain_min
    (d1 d2 d3 d4 m R : Int) (hm : 0 < m) (hR : 1 ≤ R) :
    let a := adverseWeight m R d1
    let b := adverseWeight m R d2
    let c := adverseWeight m R d3
    let d := adverseWeight m R d4
    (m ≤ a ∧ a ≤ R * m) ∧
    (m ≤ b ∧ b ≤ R * m) ∧
    (m ≤ c ∧ c ≤ R * m) ∧
    (m ≤ d ∧ d ≤ R * m) ∧
    (a * d1 + b * d2 + c * d3 + d * d4 =
      m * (adverseTerm R d1 + adverseTerm R d2 + adverseTerm R d3 + adverseTerm R d4)) ∧
    (∀ a' b' c' d' : Int,
      (m ≤ a' ∧ a' ≤ R * m) →
      (m ≤ b' ∧ b' ≤ R * m) →
      (m ≤ c' ∧ c' ≤ R * m) →
      (m ≤ d' ∧ d' ≤ R * m) →
      a * d1 + b * d2 + c * d3 + d * d4 ≤ a' * d1 + b' * d2 + c' * d3 + d' * d4) := by
  dsimp only
  have heq :
      adverseWeight m R d1 * d1 + adverseWeight m R d2 * d2 +
      adverseWeight m R d3 * d3 + adverseWeight m R d4 * d4 =
      m * (adverseTerm R d1 + adverseTerm R d2 + adverseTerm R d3 + adverseTerm R d4) := by
    rw [adverseWeight_mul, adverseWeight_mul, adverseWeight_mul, adverseWeight_mul,
        Int.mul_add, Int.mul_add, Int.mul_add]
  refine ⟨adverseWeight_mem m R d1 hm hR,
          adverseWeight_mem m R d2 hm hR,
          adverseWeight_mem m R d3 hm hR,
          adverseWeight_mem m R d4 hm hR,
          heq, ?_⟩
  intro a' b' c' d' ha hb hc hd
  rw [heq]
  exact weighted_dot_ge_adverse d1 d2 d3 d4 a' b' c' d' m R ha hb hc hd

end AdverseWeightBound

#print axioms AdverseWeightBound.weighted_dot_pos
#print axioms AdverseWeightBound.adverse_endpoints_attain_min
