import Std
namespace EctRanking
-- For a fixed score, a checkerboard change of cell frequencies preserves
-- both exposure margins and the complementary margins.
theorem margins (both p c neither k : Int) :
    (both+k)+(p-k) = both+p ∧ (both+k)+(c-k) = both+c ∧
    (c-k)+(neither+k) = c+neither ∧ (p-k)+(neither+k) = p+neither := by omega

theorem flip : 22*82 < 323*6 ∧ 25*82 > 326*6 := by decide
end EctRanking
