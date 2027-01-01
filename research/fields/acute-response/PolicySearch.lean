import Std

namespace Selection

-- Arbitrary fixed-point scores. Lower is better. Allow ties.
def Wins {R : Type} (loss : R → Int) (i : R) := ∀ j, loss i ≤ loss j

theorem pairedGap {R : Type} (a b : R → Int) (i j : R)
    (left : Wins a i) (right : Wins b j) :
    a i + b j ≤ b i + a j ∧
    (a i + b j = b i + a j ↔ Wins a j ∧ Wins b i) := by
  have h := left j
  have k := right i
  constructor
  · omega
  constructor
  · intro eq
    constructor
    · intro t
      have ht := left t
      omega
    · intro t
      have ht := right t
      omega
  · rintro ⟨u,v⟩
    have hu := u i
    have hv := v j
    omega

-- The gap places no sign restriction on the independent evaluation.
theorem eitherSign (z : Int) :
    ∃ a b : Bool → Int, a false = 0 ∧ b false = 0 ∧
    Wins a true ∧ a true < 0 ∧ b true = z := by
  refine ⟨(fun i => if i then -11 else 0), (fun i => if i then z else 0),
    rfl, rfl, ?_, by decide, rfl⟩
  intro j
  cases j <;> decide

end Selection
