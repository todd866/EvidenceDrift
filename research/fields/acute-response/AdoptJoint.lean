import Std
namespace AdoptJoint

-- u observed on both, k joint remissions, d discordant. At most 164 guided
-- and 188 controls can have observed PROMIS nonremission. Hence u ≤ f+k+d.
theorem unavoidable (u k d : Nat) (h : 284 ≤ u) (a : u ≤ 164+k+d)
    (b : k ≤ 95) : 25 ≤ d := by omega

theorem usual (u k d : Nat) (h : 278 ≤ u) (a : u ≤ 188+k+d)
    (b : k ≤ 65) : 25 ≤ d := by omega

-- If guided joint remission does no better than controls it cannot beat
-- even the control upper bound 65/278.
theorem reversal (u k d : Nat) (h : 284 ≤ u) (a : u ≤ 164+k+d)
    (b : 278*k ≤ 65*u) : 27*u ≤ 142*d := by
  by_cases hu : u = 284
  · have hk : k ≤ 66 := by omega
    omega
  · have hu2 : 285 ≤ u := by omega
    omega

-- At maximum overlap, paired guided positives total at least 153+94.
theorem maximal (k d : Nat) (a : 247 ≤ 2*k+d)
    (b : 309*k ≤ 65*317) : 115 ≤ d := by omega
end AdoptJoint

namespace AdoptJoint
-- Among those with both scores, a meet PROMIS and k meet both.
-- m is the count missing BOTH. At most 65-m PROMIS positives lack PHQ.
theorem paired (a k m : Nat) (prom : 275+m ≤ a+65) (phq : k ≤ 160)
    (sub : k ≤ a) :
    50+m ≤ a-k ∧ 5*a ≤ 21*(a-k) := by omega

-- The lower bound on the proportion rises with joint missingness.
theorem frontier (a k m : Nat) (prom : 210+m ≤ a) (phq : k ≤ 160)
    (sub : k ≤ a) :
    (50+m)*a ≤ (210+m)*(a-k) := by
  have h := Nat.mul_le_mul prom phq
  have v : (210+m)*a = (210+m)*(a-k) + (210+m)*k := by
    rw [← Nat.mul_add, Nat.sub_add_cancel sub]
  rw [Nat.add_mul] at v
  rw [Nat.mul_comm a 160] at h
  rw [Nat.add_mul]
  omega
end AdoptJoint
