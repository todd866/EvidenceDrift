-- Selected JATS claims. k permits arbitrary rational refinement of each rounding box.
namespace IntervalClaims

-- PMC6946283 OR 0.80 0.51 1.27
theorem ci_31689753_0_inside_significant (k est lo hi : Int) (hk : 0 < k) (_he : 159*k ≤ est ∧ est ≤ 161*k) (_hl : 101*k ≤ lo ∧ lo ≤ 103*k) (_hu : 253*k ≤ hi ∧ hi ≤ 255*k) (p den : Int) (hp : 29*k ≤ p ∧ p ≤ 31*k) (hd : den = 2000*k) : lo < 200*k ∧ 200*k < hi ∧ 20*p ≤ den := by omega

-- PMC10881542 SMD 1.85 0.87 2.82
theorem ci_38390125_1_small_p_normal (k est lo hi : Int) (hk : 0 < k) (_he : 369*k ≤ est ∧ est ≤ 371*k) (_hl : 173*k ≤ lo ∧ lo ≤ 175*k) (_hu : 563*k ≤ hi ∧ hi ≤ 565*k) (p den : Int) (hp : 0*k ≤ p ∧ p ≤ 2*k) (hd : den = 200000*k) : lo < hi ∧ 392*est < 441*(hi-lo) ∧ -392*est < 441*(hi-lo) ∧ 100000*p ≤ den := by omega

-- PMC11934660 SMD 5.16 2.95 4.26
theorem ci_40128791_2_above (k est lo hi : Int) (hk : 0 < k) (_he : 1031*k ≤ est ∧ est ≤ 1033*k) (_hl : 589*k ≤ lo ∧ lo ≤ 591*k) (_hu : 851*k ≤ hi ∧ hi ≤ 853*k) : hi < est := by omega

-- PMC13132865 SMD -2.64 3.56 -1.73
theorem ci_42078932_3_reversed (k est lo hi : Int) (hk : 0 < k) (_he : -529*k ≤ est ∧ est ≤ -527*k) (_hl : 711*k ≤ lo ∧ lo ≤ 713*k) (_hu : -347*k ≤ hi ∧ hi ≤ -345*k) : hi < lo := by omega
end IntervalClaims
