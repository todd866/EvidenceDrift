import Std
namespace Anthropology

-- A high-dimensional record with a completely lost component. Whatever
-- likelihood function is used on the surviving record, its value is
-- invariant to replacement of the erased history.
theorem lostShore {Inland Shore Record Score : Type} (recover : Inland → Record)
    (score : Record → Score) (i : Inland) (a b : Shore) :
    let observe : Inland × Shore → Record := fun h => recover h.1
    score (observe (i,a)) = score (observe (i,b)) := rfl

-- With partial transmission, a record can retain the size of the network
-- and the combined throughput of two routes while losing their direction.
-- The reversal persists for positive transfers and positive base sizes.
structure Network where
  shore : Nat
  interior : Nat
  toShore : Nat
  toInterior : Nat

def surviving (n : Network) :=
  (n.shore + n.interior, n.toShore + n.toInterior)

def contributesOutward (n : Network) := n.toShore < n.toInterior

theorem exchange (base extra transfers gap : Nat) (h : 0 < gap) :
    let a : Network := ⟨base+extra, base, transfers, transfers+gap⟩
    let b : Network := ⟨base, base+extra, transfers+gap, transfers⟩
    surviving a = surviving b ∧ contributesOutward a ∧ ¬ contributesOutward b := by
  simp [surviving, contributesOutward]
  omega

-- Even when something survives: counts = exposures × injury fraction ×
-- ascertainment fraction. Denominators of 100 cancel in comparisons.
structure Context where
  contacts : Nat
  injuryPct : Nat
  observedPct : Nat

def traceCount (c : Context) := c.contacts * c.injuryPct * c.observedPct / 10000

-- The two histories preserve even the whole injury count. The fractions
-- are invented to show the ambiguity, not fitted to archaeological data.
theorem sameRecord :
    traceCount ⟨1000, 10, 50⟩ = traceCount ⟨200, 50, 50⟩ ∧
    traceCount ⟨1000, 10, 50⟩ = 50 := by decide

-- SCCS 1774 and 1666, 15/23 vs 3/11 moderate-or-higher, with seven
-- and four missing respectively. Even the opposing completions differ.
theorem revenge (a b : Nat) (hb : b ≤ 4) :
    (3+b)*30 < (15+a)*15 := by omega

-- Allowing one rating error in the smaller group can reverse the order.
theorem fragile : (3+4+1)*30 > 15*15 := by decide

-- R-squared: the larger design can set every added coefficient to zero.
-- Therefore its minimum squared error cannot be greater on the same rows.
theorem nested {Small Big : Type} (small : Small → Nat) (big : Big → Nat)
    (embed : Small → Big) (same : ∀ s, big (embed s) = small s)
    (s : Small) (b : Big) (best : ∀ t, big b ≤ big t) :
    big b ≤ small s := by
  rw [← same s]
  exact best (embed s)

-- Reported increments in hundredths of one percentage point.
-- Two roundings can conceal a gap of at most one unit.
def incompatible (one joint : Nat) := joint + 1 < one

theorem supplement :
    incompatible 39 32 ∧ incompatible 132 109 ∧ incompatible 133 115 := by
  unfold incompatible
  decide

-- With a contact offset along the force axis the added moment vanishes.
-- For an offset (0,d,0), the vector product with (x,y,z) is (dz,0,-dx).
def moment (d x _y z : Int) : Int × Int × Int := (d*z, 0, -(d*x))

theorem axial (d e f : Int) : moment d 0 f 0 = moment e 0 f 0 := by
  simp [moment]

end Anthropology
