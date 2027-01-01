import Std

namespace RasJoint

abbrev Score := Bool → Bool → Bool → Int

def evenSum (f : Score) : Int :=
  f false false false + f false true true + f true false true + f true true false

def oddSum (f : Score) : Int :=
  f true true true + f true false false + f false true false + f false false true

/-- Any sum of terms involving at most two switches is blind to parity.
A fixed background may enter each term arbitrarily. -/
theorem pairBlind (ab ac bc : Bool → Bool → Int) :
    let f : Score := fun a b c => ab a b + ac a c + bc b c
    evenSum f = oddSum f := by
  simp only [evenSum, oddSum]
  omega

def flag (a b c : Bool) : Int :=
  if 14 + a.toNat + b.toNat + c.toNat ≥ 16 then 1 else 0

theorem threshold : evenSum flag = 3 ∧ oddSum flag = 1 := by decide

theorem noPairRepresentation :
    ¬ ∃ ab ac bc : Bool → Bool → Int,
      ∀ a b c, flag a b c = ab a b + ac a c + bc b c := by
  rintro ⟨ab, ac, bc, h⟩
  have eq : flag = fun a b c => ab a b + ac a c + bc b c :=
    funext fun a => funext fun b => funext fun c => h a b c
  have hh : evenSum flag = oddSum flag := by rw [eq]; exact pairBlind ab ac bc
  have := threshold
  omega

end RasJoint
