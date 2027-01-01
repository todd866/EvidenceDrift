-- Common scale 4 * 36 * 43 * 42 for the central grid, equal homes.
def nearby : Nat := 64*43*42 + 23*36*42 + 23*36*43
def across : Nat := 21*43*42 + 21*36*42

-- Among b closures, a affect the associated pair of sites.
theorem switch (a b : Nat) (h : a ≤ b) :
    nearby * (b-a) < across * b ↔ 19381*b < 30994*a := by
  unfold nearby across
  omega

-- Added MH agreement gives four new returns at M and twenty at H.
theorem full_single :
    nearby + 4*43*42 + 20*36*42 =
    32*43*42 + 36*43*42 + 43*36*42 + 23*36*43 := by
  decide
