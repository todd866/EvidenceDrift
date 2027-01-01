import Std

namespace QualityTrade
-- A two-by-two table with fixed margins. Both events are defined on
-- the same roster. This says nothing about later outcome measurement.
def feasible (n a b x : Nat) : Prop :=
  ∃ onlyA onlyB neither : Nat, a = x + onlyA ∧ b = x + onlyB ∧
    n = x + onlyA + onlyB + neither

theorem overlap (n a b x : Nat) :
    feasible n a b x ↔ x ≤ a ∧ x ≤ b ∧ a+b ≤ n+x := by
  unfold feasible
  constructor
  · rintro ⟨u,v,w,h1,h2,h3⟩
    omega
  · intro h
    exact ⟨a-x,b-x,n+x-(a+b),by omega⟩

theorem two_trials (t : Nat) :
    (∃ x y, feasible 160 144 21 x ∧ feasible 174 162 23 y ∧ t = x+y)
    ↔ 16 ≤ t ∧ t ≤ 44 := by
  simp only [overlap]
  constructor
  · rintro ⟨x,y,hx,hy,ht⟩
    omega
  · intro h
    exact ⟨min 21 (t-11), t-min 21 (t-11), by omega⟩
end QualityTrade
