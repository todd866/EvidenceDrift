-- At fixed displacement, perturbing depths by at most e moves their
-- minimum by at most e. The re-zeroed spring compression can move by 2e.
def compression (travel depth lowest : Int) : Int :=
  max 0 (travel - (depth - lowest))

theorem gapBound (t d d' m m' e : Int)
    (hd : -e ≤ d' - d ∧ d' - d ≤ e)
    (hm : -e ≤ m' - m ∧ m' - m ≤ e) :
    -2*e ≤ compression t d' m' - compression t d m ∧
    compression t d' m' - compression t d m ≤ 2*e := by
  unfold compression
  omega

-- Depths [0,4] become [1,3]. At the second point the gap shrinks by two.
example : compression 4 3 1 - compression 4 4 0 = 2 := by decide
