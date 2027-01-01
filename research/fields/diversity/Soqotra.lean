namespace Soqotra

-- Every nonterminal calibrated interval is contained within
-- [641, 1220]. A gap of 600 years needs the final observation.
theorem endpoint (early late : Int) (lo : 641 ≤ early)
    (gap : early + 600 ≤ late) (either : late ≤ 1220 ∨ 1660 ≤ late) :
    1660 ≤ late := by omega

-- Mean-date version for the main directly dated group.
theorem meanEndpoint (early late : Int) (lo : 668 ≤ early)
    (gap : early + 500 < late) (either : late ≤ 1168 ∨ late = 1762) :
    late = 1762 := by omega

end Soqotra
