import Std
namespace Inland
-- Cross products for small/large vs 13411/3050.
-- At most one negative unit. All others contribute at least 357658.
theorem small (good bad : Nat) (one : bad ≤ 1) (size : 2 ≤ good + bad) :
    157111*bad < 357658*good := by omega

-- For cores, after two possible negative terms, the cheapest four
-- positive terms cost 386,704,1504,1664. A fifth costs at least 2400.
theorem cores (a b c d rest neg : Nat)
    (ha : a ≤ 1) (hb : b ≤ 1) (hc : c ≤ 1) (_hd : d ≤ 1)
    (many : 5 ≤ a+b+c+d+rest) (loss : neg ≤ 4116+682) :
    neg < 386*a+704*b+1504*c+1664*d+2400*rest := by omega

theorem recovery (removed : Nat) (le : removed ≤ 11873) :
    (3050*(11873-removed) ≤ 13411*1586 ↔ 4900 ≤ removed) := by omega
end Inland
