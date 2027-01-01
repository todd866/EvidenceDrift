import Std
namespace MoundCounts

-- For a place, the union of date events contains every one of them
-- and cannot exceed their sum or the entire sample space.
-- Add one event, with overlap i and total mass n, to a union of mass u.
theorem bounds (u i a n lo hi : Nat)
    (hu : lo ≤ u) (hv : u ≤ hi) (hiu : i ≤ u) (hia : i ≤ a)
    (hn : u + a - i ≤ n) :
    max lo a ≤ u + a - i ∧ u + a - i ≤ min n (hi + a) := by omega

-- Conservative outward bounds in thousandths of expected place counts.
theorem scale (a b c : Int)
    (ha : 35192 ≤ a) (hb : 20730 ≤ b) (hb' : b ≤ 22092)
    (hc : 17397 ≤ c) (hc' : c ≤ 19104) :
    13100 ≤ a-b ∧ 1626 ≤ b-c ∧ 2*(b-c) < a-b := by omega
end MoundCounts
