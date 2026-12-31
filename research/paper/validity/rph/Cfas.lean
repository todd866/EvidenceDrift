namespace Cfas

-- x of the ten additional IM participants have live births.
-- Vaginal event proportion exceeds IM for x = 0,1 only.
theorem reversal (x : Nat) :
    21 * 54 > (19+x) * 55 ↔ x ≤ 1 := by omega

theorem analysed : 21 * 44 < 19 * 55 := by decide

-- Entire printed interval must lie inside a symmetric multiplicative
-- equivalence margin [100/m, m/100]. m is in hundredths.
theorem margin (m : Nat) :
    (10000 ≤ 41*m ∧ 148 ≤ m) ↔ 244 ≤ m := by omega

-- With a single non-gel trial its formulation indicator is its trial
-- indicator. Moving any signed shift between the two changes no fit.
inductive Study where | devine | pabuccu | wang

def fitted (base formulation trial : Int) : Study → Int
  | .devine => base + formulation + trial
  | _ => base

theorem aliasing (base formulation trial shift : Int) :
    fitted base (formulation + shift) (trial - shift) =
    fitted base formulation trial := by
  funext s
  cases s <;> simp [fitted] <;> omega

end Cfas
