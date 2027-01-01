import Std

namespace ColonCube
abbrev Cube := Bool → Bool → Bool → Int

def SamePairs (x y : Cube) : Prop :=
  (∀ b c, x false b c + x true b c = y false b c + y true b c) ∧
  (∀ a c, x a false c + x a true c = y a false c + y a true c) ∧
  (∀ a b, x a b false + x a b true = y a b false + y a b true)

def shift (k : Int) (a b c : Bool) : Int :=
  if (a ^^ b ^^ c) then -k else k

theorem kernel (x y : Cube) (h : SamePairs x y) (a b c : Bool) :
    x a b c - y a b c = shift (x false false false - y false false false) a b c := by
  have ha := h.1 b c
  have hb := h.2.1 false c
  have hc := h.2.2 false false
  cases a <;> cases b <;> cases c <;> simp [shift] <;> omega

theorem invisible (y : Cube) (k : Int) :
    SamePairs (fun a b c => y a b c + shift k a b c) y := by
  unfold SamePairs
  refine ⟨?_, ?_, ?_⟩ <;> intro a b <;> cases a <;> cases b <;> simp [shift] <;> omega

theorem recover (x y : Cube) (h : SamePairs x y)
    (a b c : Bool) (one : x a b c = y a b c) : x = y := by
  have eq := kernel x y h a b c
  have zero : x false false false - y false false false = 0 := by
    unfold shift at eq
    split at eq <;> omega
  funext i j k
  have e := kernel x y h i j k
  rw [zero] at e
  simp [shift] at e
  omega
end ColonCube
