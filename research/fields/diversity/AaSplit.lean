namespace AaSplit
-- Equal units of protein. Isotopes in tenths per mille. The amino acid
-- budget is at most 4.6 above the plant endpoint for the printed data.
-- With the indicated conditional bulk ceilings, no mixture reaches 15.4.
theorem shortfall (plants meat low high total bulk : Nat)
    (nz : total > 0) (shares : plants + meat + low + high = total)
    (budget : 76 * meat + 194 * low + 270 * high ≤ 46 * total)
    (caps : bulk ≤ 126 * plants + 164 * meat + 223 * low + 261 * high) :
    bulk ≤ 149 * total ∧ bulk < 154 * total := by omega

-- 40-50 percent of a fifth of all protein.
theorem conversion (x total : Nat) (lo : 40 * total ≤ 500 * x)
    (hi : 500 * x ≤ 50 * total) :
    8 * total ≤ 100 * x ∧ 100 * x ≤ 10 * total := by omega
end AaSplit
