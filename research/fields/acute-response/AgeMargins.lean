namespace AgeMargins
-- Cross products compare crude risks only. k is the number exchanged
-- in each direction, leaving treatment and age event totals unchanged.
theorem pooled : 314 * 27164 < 197 * 50043 := by decide
theorem younger (k : Int) :
    (64-k)*2621 < (21+k)*4780 ↔ 10 ≤ k := by omega
theorem older (k : Int) :
    (12+k)*2397 > (24-k)*3907 ↔ 11 ≤ k := by omega
theorem reverse_both (k : Int) :
    ((64-k)*2621 < (21+k)*4780 ∧ (12+k)*2397 > (24-k)*3907) ↔
      11 ≤ k := by omega
theorem residual (n m : Nat) (hn : 3907 ≤ n) (hm : m ≤ 2417) :
    12*m < 24*n := by omega
end AgeMargins
