import Std
namespace Dens

-- Each fragment in a hypothetical allocation has at most one label of each kind.
theorem joint (n cut tooth both : Nat) (a : both ≤ cut) (b : both ≤ tooth)
    (c : cut + tooth ≤ n + both) :
    cut + tooth - n ≤ both ∧ both ≤ min cut tooth := by omega

-- Possible even with the higher tooth count in each layer.
theorem disjointPossible (b c : Nat) (hb : b ≤ 30) (hc : c ≤ 131) :
    10 + b ≤ 74 ∧ 35 + c ≤ 264 := by omega

-- No guaranteed agreement about which type is commoner.
theorem reversal : 3 + 13 < 10 + 35 ∧ 10 + 35 < 30 + 131 := by decide
-- Even with one percentage point of reading slack on both graphs,
-- an unchanged subset would require more marked fragments than its superset.
theorem nesting (b c : Nat) (hb : 39*74 ≤ 100*b) (hc : 48*264 ≤ 100*c) :
    9*301 < 100*b ∧ 10*901 < 100*c := by omega
end Dens
