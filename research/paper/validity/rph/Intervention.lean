/- Counts in TP,FP,FN,TN order. Rates to one decimal percent including ties.
   The endpoint is recorded NEI-6. No assumption about benefit from a call. -/
namespace Intervention

def Rate (x n k : Nat) : Prop :=
  0 < n ∧ (2*k-1)*n ≤ 2000*x ∧ 2000*x ≤ (2*k+1)*n

def Policy (n a b c d u o : Nat) : Prop :=
  a+b+c+d = n ∧ Rate c (c+d) u ∧ Rate b (a+b) o

def Fit (n a b c d u o s p : Nat) : Prop :=
  Policy n a b c d u o ∧ Rate a (a+c) s ∧ Rate d (b+d) p

theorem blunt (a b c d : Nat) (h : Fit 1961 a b c d 88 579 733 732) :
    a = 302 ∧ b = 415 ∧ c = 110 ∧ d = 1134 := by
  unfold Fit Policy Rate at *
  have hc : c = 110 := by omega
  have ha : a = 302 := by omega
  omega

theorem penetrating (a b c d : Nat) (h : Fit 515 a b c d 312 477 981 44) :
    a = 261 ∧ b = 238 ∧ c = 5 ∧ d = 11 := by
  unfold Fit Policy Rate at *
  omega

-- The total need not be fixed by subgroup analysis to force the reversal.
theorem reversal (a b c d e f g h i j k l : Nat)
    (overall : Fit 2476 a b c d 91 537 830 637)
    (usual : Policy 2476 e f g h 131 504)
    (single : Policy 2476 i j k l 130 488)
    (same : a+c = e+g) (same' : a+c = i+k) :
    g < k ∧ i+j < e+f := by
  unfold Fit at overall
  unfold Policy Rate at *
  omega

theorem siteTotal :
    1748 + 269 + 254 + 223 + 82 = 2476 + 100 := by decide

-- Other four sites combined. Weight refers to absolute errors, not rates.
theorem costFlip (w : Nat) :
    37*w + 126 < 43*w + 80 ↔ 8 ≤ w := by omega

-- Utrecht. Even if every intervention was in a severe case, any model
-- capture from 0 to 150 is feasible for every score yield in the ranking
-- envelope. Cells are both, service only, score only, neither.
theorem urgent (k j : Nat) (lo : 586 ≤ k) (hi : k ≤ 641) (h : j ≤ 150) :
    ∃ both serviceOnly scoreOnly neither : Nat,
      both + serviceOnly = 648 ∧ both + scoreOnly = k ∧
      both + serviceOnly + scoreOnly + neither = 920 ∧
      150-j ≤ serviceOnly ∧ j ≤ scoreOnly ∧ 150-j+j = 150 := by
  refine ⟨k-150, 798-k, 150, 122, ?_⟩
  omega

end Intervention
