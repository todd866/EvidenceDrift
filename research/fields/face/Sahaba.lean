import Std
namespace Sahaba

-- p represents projectile marks among 14 frontal lesions.
theorem frontal (p : Nat) (low : 887*18 ≤ 2000*p) (high : 2000*p < 889*18) :
    p = 8 ∧ 14 < 2*p ∧ 2*(p-1) = 14 := by omega

-- Projectiles are a subset of trauma. Equal unhealed counts exhaust the set.
theorem unhealed (p other total : Nat) (partition : p+other=total) (same : p=total) :
    other = 0 := by omega

-- Table 1 and S2 preserve the same intersection after the marginal shift.
theorem overlap (h u both : Nat) (unionCount : h+u=25+both)
    (source : (h=12 ∧ u=16) ∨ (h=11 ∧ u=17)) : both=3 := by omega
end Sahaba
