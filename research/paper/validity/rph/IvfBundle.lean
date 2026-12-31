namespace IvfBundle

-- Marginal cumulative birth risks on a shared integer scale.
-- M and C index stimulation packages, S and D transfer policies.
structure Surface where
  ms : Nat
  md : Nat
  cs : Nat
  cd : Nat

def observe (x : Surface) := (x.ms, x.cd)

def valid (n : Nat) (x : Surface) : Prop :=
  x.ms ≤ x.md ∧ x.md ≤ n ∧ x.cs ≤ x.cd ∧ x.cd ≤ n

-- Even imposing weak monotonicity of D versus S in both packages,
-- the sign of M versus C can reverse at BOTH fixed transfer policies.
theorem reversal (a b n : Nat) (ha : 0 < a) (hab : a < b) (hb : b < n) :
    ∃ x y : Surface, valid n x ∧ valid n y ∧
      observe x = (a,b) ∧ observe y = (a,b) ∧
      x.ms < x.cs ∧ x.md < x.cd ∧ y.cs < y.ms ∧ y.cd < y.md := by
  refine ⟨⟨a,a,b,b⟩, ⟨a,b+1,a-1,b⟩, ?_⟩
  simp [valid, observe, hab, Nat.le_of_lt hb]
  <;> omega

-- Figure 6 proportions rescaled to denominator 205*199.
example : ∃ x y : Surface, valid (205*199) x ∧ valid (205*199) y ∧
    observe x = (92*199,102*205) ∧ observe y = (92*199,102*205) ∧
    x.ms < x.cs ∧ x.md < x.cd ∧ y.cs < y.ms ∧ y.cd < y.md :=
  reversal _ _ _ (by decide) (by decide) (by decide)
end IvfBundle

namespace IvfBundle
-- p/P is success probability per embryo, q/Q the chance to reach
-- a second attempt given first failure. Common denominator P*P*Q.
theorem missedOpportunity (p P q Q : Nat) (hp : 0 < p) (hf : p < P) (hq : q < Q) :
    p*P*Q + (P-p)*p*q < p*P*Q + (P-p)*p*Q := by
  exact Nat.add_lt_add_left (Nat.mul_lt_mul_of_pos_left hq
    (Nat.mul_pos (Nat.sub_pos_of_lt hf) hp)) _
end IvfBundle
