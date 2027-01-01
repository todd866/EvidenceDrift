import Std
namespace Buhais
-- Tenths of a kilometre and conservative rounded bounds for the 59 ka,
-- five-record scenario. One feasible crossing suffices to bound the optimum.
theorem crossing (dry walk water setup : Int)
    (a : 9040 ≤ dry) (b : walk ≤ 3330) (c : water ≤ 126)
    (d : setup ≤ 5000) : walk + 5*water + setup < dry := by omega

-- Above this fixed charge, even the best crossing fails to improve
-- on the all-land route in the other 59 ka scenario.
theorem detour (dry best setup : Int) (a : dry ≤ 4100)
    (b : 3680 ≤ best) (c : 420 ≤ setup) : dry ≤ best + setup := by omega

theorem wider (a b : Nat → Prop) (h : ∀ i, a i → b i) (path : List Nat)
    (existsPath : ∀ i ∈ path, a i) : ∀ i ∈ path, b i := by
  intro i hi
  exact h i (existsPath i hi)
end Buhais
