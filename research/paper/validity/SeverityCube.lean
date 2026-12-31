import ClaimTransport

namespace SeverityCube
open ClaimTransport
-- Constructed example. 1000 patients per arm. High severity counts 180 and 500.
-- Cells give the deaths in de-escalated high/low, then continued high/low.
structure Deaths where
  dh : Int
  dl : Int
  ch : Int
  cl : Int

def reported (x : Deaths) :=
  (x.dh + x.dl, x.ch + x.cl, x.dh + x.ch, x.dl + x.cl)

def plausible (x : Deaths) : Prop :=
  0 ≤ x.dh ∧ x.dh ≤ 180 ∧ 0 ≤ x.dl ∧ x.dl ≤ 820 ∧
  0 ≤ x.ch ∧ x.ch ≤ 500 ∧ 0 ≤ x.cl ∧ x.cl ≤ 500 ∧
  820*x.dh > 180*x.dl ∧ x.ch > x.cl

def cube (k : Int) : Deaths := ⟨k,136-k,204-k,k-4⟩

-- Treatment by severity is fixed by design. The two remaining pairwise
-- death margins agree. Survivor margins follow by subtraction.
def fits (x : Deaths) := reported x = (136,200,204,132) ∧ plausible x

theorem sharp (x : Deaths) :
    fits x ↔ ∃ k : Int, 25 ≤ k ∧ k ≤ 103 ∧ x = cube k := by
  cases x with
  | mk a b c d =>
    simp [fits,reported,plausible,cube]
    constructor
    · intro h
      refine ⟨a, ?_⟩
      omega
    · rintro ⟨k,h⟩
      omega

-- Pooled severity mix 34% high and 66% low.
-- Score is the standardized risk difference times 100*184500
-- (184500 is divisible by 180,820,500).
def score (x : Deaths) :=
  34*(1025*x.dh - 369*x.ch) + 66*(225*x.dl - 369*x.cl)

theorem scale (k : Int) : score (cube k) = 8192*(k-54) := by
  unfold score cube
  simp
  <;> omega

def registry (x : {x // fits x}) := reported x.val

theorem sign_unavailable : ¬ Exact registry (fun x => score x.val < 0) := by
  intro h
  have ok (k : Int) (l : 25 ≤ k) (u : k ≤ 103) : fits (cube k) :=
    (sharp _).mpr ⟨k,l,u,rfl⟩
  have e := (exact_iff _ _).mp h ⟨cube 39,ok 39 (by decide) (by decide)⟩
    ⟨cube 69,ok 69 (by decide) (by decide)⟩ (by rfl)
  simp [scale] at e

end SeverityCube
