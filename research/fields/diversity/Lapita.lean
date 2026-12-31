import Std
namespace Lapita

-- If 25 observed pieces come from w parent pieces and each gives at most
-- eight observations, the three Banks observations cannot match w.
theorem parents (w b : Nat) (hw : 25 ≤ 8*w) (hb : b ≤ 3) : b < w := by omega
theorem tie : (9:Nat) + 8 + 8 = 25 := by decide

-- Compare hypothetical uniform samples given four outliers among seventeen.
theorem miss : (5:Nat)*715 > 2380 ∧ (10:Nat)*1287 < 24310 := by decide

end Lapita
