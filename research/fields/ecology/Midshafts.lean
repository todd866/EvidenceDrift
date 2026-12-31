import Std
namespace Midshafts

-- The two mark margins and their intersection fix the four observable
-- cells. They leave the order of every double-marked fragment open.
def compatible (n p t both earlier : Nat) : Prop :=
  ∃ onlyP onlyT neither later : Nat,
    onlyP + both = p ∧ onlyT + both = t ∧
    earlier + later = both ∧ onlyP + onlyT + both + neither = n

theorem order (n p t both earlier : Nat)
    (hp : both ≤ p) (ht : both ≤ t) (hn : p + t ≤ n + both) :
    compatible n p t both earlier ↔ earlier ≤ both := by
  constructor
  · rintro ⟨_,_,_,_,_,_,h,_⟩
    omega
  · intro h
    exact ⟨p-both,t-both,n+both-p-t,both-earlier,by omega,by omega,by omega,by omega⟩

example (k : Nat) : compatible 465 268 99 38 k ↔ k ≤ 38 :=
  order _ _ _ _ _ (by decide) (by decide) (by decide)

-- Cross-products for lower observed overlap than pooled independence
-- within each of the four body sizes.
example : 17*182 < 97*43 ∧ 6*82 < 44*18 ∧ 8*141 < 82*24 ∧ 7*60 < 45*14 := by decide
-- With equal weight on burnt and unburnt strata, even the smallest
-- possible tooth fraction at Blombos exceeds the largest at Klipdrift.
-- b and k are the unknown burnt-and-marked counts. Clear denominators.
theorem equalWeight (b k : Int) (hb : 0 ≤ b ∧ b ≤ 35) (hk : 0 ≤ k ∧ k ≤ 3) :
    (b*171 + (35-b)*161)*(445*79) >
    (k*79 + (3-k)*445)*(161*171) := by omega
end Midshafts
