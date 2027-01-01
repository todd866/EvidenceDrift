-- Each mask refers to the same 32 front-to-back lines.
-- A is greater front compression, B greater front tension,
-- C greater rear tension, D greater rear compression.
-- Exclude lines missing A, showing B, missing C, or showing D.
theorem opposedLines (n a b c d good : Nat)
    (cover : n ≤ good + (n-a) + b + (n-c) + d)
    (size : n = 32) (ha : a = 29) (hb : b = 3)
    (hc : c = 26) (hd : d = 3) : 17 ≤ good := by omega
