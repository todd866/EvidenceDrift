import Std
namespace PeerWard
-- x and y count people with acute return(s) but no ward return.
-- Control x of 83, programme y of 64. Cross-multiply by 216*218.
theorem reversal (x y : Nat) (hx : x ≤ 83) (hy : y ≤ 64) :
    (83-x)*218 < (64-y)*216 ↔ y+20 ≤ x := by omega

theorem tie (x y : Nat) (hx : x ≤ 83) (hy : y ≤ 64) :
    (83-x)*218 = (64-y)*216 ↔ x=83 ∧ y=64 := by omega

-- All seven missing primary outcomes allocated arbitrarily as acute or not.
-- Nonward-only differences of 16 or fewer cannot reverse the full-arm ordering.
-- At least 24 force reversal. In between, completion matters.
theorem robust (x y a b : Nat) (ha : a ≤ 4) (hb : b ≤ 3)
    (hx : x ≤ 83+a) (hy : y ≤ 64+b) :
    (x ≤ y+16 → (64+b-y)*220 ≤ (83+a-x)*221) ∧
    (y+24 ≤ x → (83+a-x)*221 < (64+b-y)*220) := by omega
end PeerWard
