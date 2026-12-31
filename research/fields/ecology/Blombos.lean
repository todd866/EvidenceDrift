import Std
namespace Blombos

-- Each row gives the worst common-weight contribution after rounding.
def cells : List (Int × Int) :=
  [(146,155),(267,213),(274,194),(245,123),(202,149),(73,26),(104,62),
   (365,81),(425,92),(498,233),(176,159),(240,258),(76,106),(86,31)]

theorem bounds : ∀ p ∈ cells,
    29784 ≤ 777*(2*p.1-1) - 411*(2*p.2+1) ∧
    145 ≤ 2*p.1-1 ∧ 2*p.2+1 ≤ 517 := by decide

-- Shared and unmatched masses on any common integer scale.
-- A reversal requires at least this much unmatched mass.
theorem necessary (shared split gap : Int)
    (bound : 29784*shared - 99822*split ≤ gap)
    (reversed : gap ≤ 0) :
    4964*(shared+split) ≤ 21601*split := by omega

example : 777*145 - 411*517 = (-99822 : Int) ∧
    29784*(21601-4964) - 99822*4964 = (0 : Int) := by decide
end Blombos
