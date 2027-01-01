namespace Negev

theorem cutoff (s t lag k : Nat) (ok : t + lag ≤ s) :
    k < s ∨ t + lag ≤ k := by omega

theorem bound (s t : Nat) (ok : t + 790 ≤ s) :
    45217 < s ∨ t ≤ 44427 := by omega

end Negev
