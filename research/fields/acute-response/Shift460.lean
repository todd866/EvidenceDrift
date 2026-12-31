namespace Shift460

-- Per-pattern dual inequality. Summing over people lower-bounds the
-- all-four count from the quarterly, prefix and suffix counts in Table 64.
theorem four (a b c d : Bool) :
    a.toNat + b.toNat + c.toNat + d.toNat + (a || b || c || d).toNat ≤
    (a || b).toNat + (a || b || c).toNat + (b || c || d).toNat +
    (c || d).toNat + (a && b && c && d).toNat := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem halves (ft usual : Nat)
    (f : ft + 186 = 164 + 148) (u : usual + 131 = 113 + 106) :
    ft = 126 ∧ usual = 88 := by omega

-- Give every recorded attendance the greatest possible overlap and
-- discard up to four positive histories with uncertain timing.
theorem unpaired (both uncertain : Nat) (h : both ≤ 173) (k : uncertain ≤ 4) :
    140 ≤ 317 - both - uncertain := by omega

theorem reversal :
    49 * 200 < 59 * 260 ∧ 93 * 200 > 16 * 260 := by decide
end Shift460
