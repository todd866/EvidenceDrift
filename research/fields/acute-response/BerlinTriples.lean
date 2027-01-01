import Std

namespace BerlinTriples

def bit (x : Bool) : Int := if x then 1 else 0

def burden (p r e c s : Int) : Int :=
  if p + r + e + c + s ≥ 3 then 1 else 0

def lower (p e c s : Int) : Int :=
  -c - s + p*c + p*s + e*c + e*s + c*s - 2*p*c*s

def twiceUpper (p r e c s : Int) : Int :=
  2*r + s - p*r + 2*p*c + 2*p*s + r*e - r*c - r*s - e*s + 2*c*s - 4*p*c*s

theorem pointwise : ∀ a b d f g : Bool,
    let p := bit a
    let r := bit b
    let e := bit d
    let c := bit f
    let s := bit g
    lower p e c s ≤ burden p r e c s ∧
    2 * burden p r e c s ≤ twiceUpper p r e c s := by decide

def cancerFloor (triple : Int) : Int :=
  -227 - 160 + 118 + 84 + 204 + 151 + 103 - 2*triple

def otherCeiling2 (triple : Int) : Int :=
  2*39 + 44 - 27 + 2*47 + 2*26 + 28 - 26 - 16 - 40 + 2*30 - 4*triple

/-- The inputs are aggregate inequalities obtained by summing the
pointwise bounds with fixed single and pair counts. -/
theorem six (x y tx ty : Int)
    (hx : cancerFloor tx ≤ x) (hy : 2*y ≤ otherCeiling2 ty)
    (a : tx ≤ 60+6) (b : 22-6 ≤ ty) :
    729*y < 479*x := by
  unfold cancerFloor at hx
  unfold otherCeiling2 at hy
  omega

example : 479 * 139 < 729 * 92 := by decide

end BerlinTriples
