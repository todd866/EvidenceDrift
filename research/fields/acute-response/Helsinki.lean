import Std

-- Each arm partitions into eligible and outside. Disjointness is encoded
-- by the assumption that the two eligible counts sum to at most the cap.
theorem outside_min (s l cap es el os ol : Nat)
    (hs : s = es + os) (hl : l = el + ol) (budget : es + el ≤ cap) :
    s + l - cap ≤ os + ol := by omega

example (es el os ol : Nat) (hs : 91 = es + os) (hl : 115 = el + ol)
    (h : es + el ≤ 161) : 45 ≤ os + ol :=
  outside_min 91 115 161 es el os ol hs hl h

example (es el os ol : Nat) (hs : 79 = es + os) (hl : 106 = el + ol)
    (h : es + el ≤ 161) : 24 ≤ os + ol :=
  outside_min 79 106 161 es el os ol hs hl h
