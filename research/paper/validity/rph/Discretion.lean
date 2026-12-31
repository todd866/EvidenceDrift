/- Published counts as hypotheses. A route is not an intention, and no
   classification theorem asserts that patients benefit from a given route. -/
namespace Discretion

-- Each outcome by destination cell has two flags, A and B, with unknown overlap.
-- The four raw cell counts supply total, marginal A, marginal B, and neither.
def Neither (t a b outside : Nat) : Prop :=
  ∃ ab onlyA onlyB : Nat, ab + onlyA + onlyB + outside = t ∧
    ab + onlyA = a ∧ ab + onlyB = b

theorem range (t a b x : Nat) (h : Neither t a b x) :
    t ≤ x + a + b ∧ x + a ≤ t ∧ x + b ≤ t := by
  unfold Neither at h
  omega

-- The lower bound is conditional on the four integer margins in each stratum.
-- p = severe and Level I; q = nonsevere and I; r,s = severe, other elsewhere.
theorem central (p q r s : Nat)
    (hp : Neither 341 155 126 p)
    (hq : Neither (1724-341) (357-155) (503-126) q)
    (hr : Neither (435-341) (158-155) (138-126) r)
    (hs : Neither (4950-1724-(435-341)) (493-357-(158-155)) (939-503-(138-126)) s) :
    60 * 2575 ≤ p*s ∧ q*r ≤ 1006 * 82 ∧ 187 * (q*r) < 100 * (p*s) := by
  unfold Neither at *
  have lo := Nat.mul_le_mul (show 60 ≤ p by omega) (show 2575 ≤ s by omega)
  have hi := Nat.mul_le_mul (show q ≤ 1006 by omega) (show r ≤ 82 by omega)
  omega

theorem brabant (p q r s : Nat)
    (hp : Neither 120 53 27 p)
    (hq : Neither (1882-120) (213-53) (174-27) q)
    (hr : Neither (165-120) (59-53) (36-27) r)
    (hs : Neither (6859-1882-(165-120)) (510-213-(59-53)) (581-174-(36-27)) s) :
    40 * 4243 ≤ p*s ∧ q*r ≤ 1602 * 36 ∧ 294 * (q*r) < 100 * (p*s) := by
  unfold Neither at *
  have lo := Nat.mul_le_mul (show 40 ≤ p by omega) (show 4243 ≤ s by omega)
  have hi := Nat.mul_le_mul (show q ≤ 1602 by omega) (show r ≤ 36 by omega)
  omega

-- Rounded percentage at precision 1/scale, where 100 is 100 percent.
def Rounds (k n target scale : Nat) : Prop :=
  0 < n ∧ (2*target-1)*n ≤ 2*scale*k ∧ 2*scale*k < (2*target+1)*n

-- In a 244-person table with 52 positives there can be at most 192 TN.
-- With zero FN the NPV is 100 percent. With even one it is at most 192/193.
theorem impossibleOld (tn fn : Nat) (h : tn ≤ 192) :
    ¬ Rounds tn (tn+fn) 996 1000 := by
  unfold Rounds
  by_cases z : fn = 0 <;> omega

theorem simplified (tp fp fn tn : Nat)
    (urgent : tp + fn = 52) (other : fp + tn = 192)
    (ppv : Rounds tp (tp+fp) 58 100) (npv : Rounds tn (tn+fn) 96 100) :
    (tp = 45 ∧ (fp = 32 ∨ fp = 33)) ∨ (tp = 46 ∧ (fp = 33 ∨ fp = 34)) := by
  unfold Rounds at *
  omega

-- Christchurch. The printed surgery counts and rates force the denominators.
theorem christchurch (a b : Nat) (hc : Rounds 163 a 610 1000)
    (hn : Rounds 57 b 356 1000) : a = 267 ∧ b = 160 ∧ a+b ≠ 378 := by
  unfold Rounds at *
  omega

-- Tromsø. A pair of activated subgroups, each outcome with its own ranking.
-- Suppose a nondecreasing function maps percentage with ISS>15 to
-- percentage with an emergency procedure. Exact rates in these rows rule it out.
theorem endpointReversal :
    ¬ ∃ f : Nat → Nat, (∀ x y, x ≤ y → f x ≤ f y) ∧
      f (100 * 8 / 10) = 100 * 1 / 10 ∧ f (100 * 0 / 5) = 100 * 3 / 5 := by
  rintro ⟨f, mono, paralysis, penetrating⟩
  have h := mono (100 * 0 / 5) (100 * 8 / 10) (by decide)
  rw [paralysis, penetrating] at h
  omega

end Discretion
