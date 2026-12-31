import Std

namespace AlertCut
-- t is sensitivity in tenths of a percent, allowing ties either way.
def rounds (k t : Nat) : Prop :=
  2000*k ≤ (2*t+1)*205 ∧ 2*t*205 ≤ 2000*k+205

theorem strict (a b : Nat) (ha : rounds a 244)
    (hb : ∃ t, 210 ≤ t ∧ t ≤ 244 ∧ rounds b t) :
    a = 50 ∧ 43 ≤ b ∧ b ≤ a := by
  obtain ⟨t, _, _, hr⟩ := hb
  unfold rounds at ha hr
  omega

-- Every possible overlap of two sets with 50 detected event visits is feasible.
theorem overlap (both : Nat) :
    (∃ left right neither : Nat, both + left = 50 ∧ both + right = 50 ∧
      both + left + right + neither = 205) ↔ both ≤ 50 := by
  constructor
  · rintro ⟨l,r,n,h,_,_⟩
    omega
  · intro h
    exact ⟨50-both,50-both,105+both,by omega,by omega,by omega⟩
end AlertCut
