namespace SwimChange
-- Hours in hundredths. Missing swimmers contribute at least zero.
-- Even with favourable rounding, 8.90 hours per missing control falls short.
theorem activity (s c lostS lostC : Nat)
    (hs : 445 ≤ s) (hc : c ≤ 245) (h : lostC ≤ 26*890) :
    128*(80*c+lostC) < 106*(116*s+lostS) := by omega

-- Annual group difference and standard error, both in tenths of a gram.
-- Multiply by two years and scale to thousandths of a gram.
theorem limits :
    2*((-132 : Int)*100 - 196*106) = -67952 ∧
    2*((-132 : Int)*100 + 196*106) = 15152 := by decide

-- Four displayed means at half a unit each give at most two units
-- of error. Double units to include half steps.
theorem siteContrasts (hip subtotal leg : Int)
    (a : 44-4 ≤ hip) (b : subtotal ≤ -2+4) (c : leg ≤ -28+4) :
    0 < hip ∧ subtotal < hip ∧ leg < 0 := by omega
end SwimChange
