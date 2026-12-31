import Std
namespace Wallacea

-- a and b are the retained sides of the match containing the only
-- early human row. This is a sensitivity assumption, not a deletion rule.
theorem exclusive (a b : Nat) (one : a + b = 1) :
    (a = 1 ∧ b = 0) ∨ (a = 0 ∧ b = 1) := by omega

-- Tenths per mille. Independent bounded shifts of up to 2.6 per mille
-- on either side leave the early carbon value above every local land proxy.
theorem separation (human animal : Int) (h : -56 - 26 ≤ human)
    (t : animal ≤ -110 + 26) : animal < human := by omega

-- Four slots at each site. Three split pairs take three slots per site.
-- The fourth inland slot matches the fixed early row. Six choices remain
-- for the fourth coastal slot under the conditional allocation model.
theorem allocations : 2^3 * 6 = 48 ∧ 715 * 126 = 90090 := by decide
end Wallacea
