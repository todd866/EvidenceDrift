import Std
namespace QofLeeds

-- A hypothetical register split into eight disjoint cells.
structure Cells where
  none : Nat
  screen : Nat
  diagnosis : Nat
  prescription : Nat
  sd : Nat
  sp : Nat
  dp : Nat
  sdp : Nat

def totals (c : Cells) : Nat × Nat × Nat × Nat :=
  (c.none+c.screen+c.diagnosis+c.prescription+c.sd+c.sp+c.dp+c.sdp,
   c.screen+c.sd+c.sp+c.sdp, c.diagnosis+c.sd+c.dp+c.sdp,
   c.prescription+c.sp+c.dp+c.sdp)
def register := (37229,2830,435,1306)
def witness (k : Nat) : Cells :=
  ⟨32658+2*k,2830-k,435-k,1306-k,0,0,0,k⟩

theorem sharp (k : Nat) :
    (∃ c, totals c = register ∧ c.sdp = k) ↔ k ≤ 435 := by
  constructor
  · rintro ⟨c,h,rfl⟩
    simp [totals,register] at h
    omega
  · intro h
    refine ⟨witness k, ?_, rfl⟩
    simp [totals,register,witness]
    <;> omega
#print axioms sharp
end QofLeeds
