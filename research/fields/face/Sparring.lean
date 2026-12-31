import Std
namespace Sparring

-- Hypothetical harmonization of 2959 locations with 2960 classified events.
-- Put the extra event in either band or elsewhere. a,b count prolonged
-- contacts removed from the upper and lower bands respectively.
theorem definite (a b u v : Nat) (long : a+b ≤ 352) (gap : u+v ≤ 1) :
    1019 * (2027+u+v-a-b) ≤ 1676 * (1371+u-a) ∧
    1676 * (1371+u-a) ≤ 1372 * (2027+u+v-a-b) := by omega

-- Weighted differences from CT1500 height 25 in units of 1e-5.
-- k low-zone events at +4, the others at 0. Keep bottom at -8.
def advantage (k : Int) : Int :=
  279*378067 + 1092*169699 - 61*2359017 - (595-k)*847522 - k*5260

-- Each height difference comes from two rounded numbers, error at most
-- one unit per event. The sign still flips between 424 and 425.
theorem switch (k error : Int) (lo : -2027 ≤ error) (hi : error ≤ 2027) :
    0 < advantage k + error ↔ 425 ≤ k := by
  unfold advantage
  omega

end Sparring
