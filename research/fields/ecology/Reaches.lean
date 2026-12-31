import Std
namespace Reaches
-- For a fixed camp and channel, monotone distances to connected
-- seawater give opposite binding endpoints. All units are arbitrary.
theorem endpoints (seaLow seaNow riverNow riverHigh limit setback : Nat)
    (camp : seaNow ≤ seaLow) (channel : riverHigh ≤ riverNow)
    (coast : seaLow ≤ limit) (inland : setback ≤ riverHigh) :
    seaNow ≤ limit ∧ setback ≤ riverNow := by omega

-- Integer percentage bounds rounded down from the fine grid.
-- For every 100 units in reach, at least 75 are submerged. Of those,
-- at least 78 percent have a path to a surviving candidate base.
theorem separated (linked submerged reached : Nat)
    (a : 75 * reached ≤ 100 * submerged)
    (b : 78 * submerged ≤ 100 * linked) :
    585 * reached ≤ 1000 * linked := by omega
end Reaches
