-- Calendar ages in years BP. The shore date is moved towards the present.
theorem necessary_shift (shore inland shift : Int)
    (hs : 2100 ≤ shore) (hi : inland ≤ 1525)
    (overlap : shore - shift = inland) : 575 ≤ shift := by omega

-- Changes in one fixed weighted f4 projection, expressed in common integer
-- units. Opposite shifts in the projection can leave any baseline unchanged.
def projection (base east west : Int) := base + east - west

theorem same_projection (base east west extra : Int) :
    projection base (east + extra) (west + extra) =
    projection base east west := by
  unfold projection
  omega

-- A bound on the countervailing contribution restores a one-sided bound.
theorem bounded_input (base east west tolerance cap : Int)
    (small : projection base east west ≤ base + tolerance)
    (limited : west ≤ cap) : east ≤ tolerance + cap := by
  unfold projection at small
  omega

-- With only one inland site, a boundary cost on cross-site edges is
-- indistinguishable from adding the same amount to that site's own term.
theorem one_inland (x y boundary : Int) :
    x + y + boundary = (x + boundary) + y := by omega

-- In a four-way contrast, each endpoint contributes once with each sign.
theorem remove_offsets (ij kl jk il i j k l : Int) :
    (ij + i + j) + (kl + k + l) - (jk + j + k) - (il + i + l) =
    ij + kl - jk - il := by omega
