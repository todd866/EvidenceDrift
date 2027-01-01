namespace LungSeven
-- Synthetic integer witnesses. No participant records.
def ageT : List Int := [25,25,25,51,51,51,56,56,56,64,64,64,65,65,68,70]
def ageC : List Int := [29,49,50,55,55,55,56,56,56,57,60,63,67,70,70,71]
def preT : List Int := [5,9,9,9,9,9,14,14,16,16,16,17,17,19,19,20]
def preC : List Int := [4,5,7,9,9,9,9,9,12,14,15,15,15,16,18,20]
def postT : List Int := [2,4,4,5,5,5,11,11,6,6,6,10,10,9,9,7]
def postC : List Int := [4,9,4,7,7,7,8,8,10,18,11,15,16,13,12,10]

-- Means and sample SDs in hundredths, inclusive half-unit rounding.
def fits (xs : List Int) (m s : Int) : Bool :=
  let u := xs.sum
  let v := (xs.map fun x => x*x).sum
  let w := 40000*(16*v-u*u)
  decide (xs.length = 16 ∧ (2*m-1)*16 ≤ 200*u ∧ 200*u ≤ (2*m+1)*16 ∧
    240*(2*s-1)^2 ≤ w ∧ w ≤ 240*(2*s+1)^2)

def chosen (indices : List Nat) (xs : List Int) : Int :=
  (indices.map fun i => xs[i]!).sum

def valid (indices : List Nat) : Bool :=
  decide (indices.length = 4 ∧ indices.Nodup) && indices.all (· < 16)

def treated := [3,6,7,11]
def controlA := [6,9,12,13]
def controlB := [2,5,14,15]

set_option maxRecDepth 8192
set_option maxHeartbeats 1500000
theorem margins :
    fits ageT 5350 1539 ∧ fits ageC 5744 1029 ∧
    fits preT 1363 462 ∧ fits postT 688 278 ∧
    fits preC 1163 467 ∧ fits postC 994 406 ∧
    fits (List.zipWith (· - ·) preT postT) 675 330 ∧
    fits (List.zipWith (· - ·) preC postC) 169 342 := by decide +kernel

-- Assign the four ages >=65 to the indicated indices in each arm.
-- Both controls keep all score pairs fixed, including their covariance.
theorem reversal :
    (ageT.filter (· ≥ 65)).length = 4 ∧ (ageC.filter (· ≥ 65)).length = 4 ∧
    valid treated ∧ valid controlA ∧ valid controlB ∧
    chosen treated preT = 54 ∧ chosen controlA preC = 54 ∧ chosen controlB preC = 54 ∧
    chosen treated postT = 37 ∧ chosen controlA postC = 55 ∧ chosen controlB postC = 33 ∧
    chosen controlB postC < chosen treated postT ∧ chosen treated postT < chosen controlA postC :=
  by decide +kernel
end LungSeven
