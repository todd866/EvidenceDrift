namespace Night

-- Within each arm, only the first three cells count toward the composite.
def Fits (d r b e s c : Nat) : Prop :=
  d+r+b = 516 ∧ e+s+c = 584 ∧ d+b+e+c = 273 ∧ r+b+s+c = 865

theorem pooled {d r b e s c : Nat} (h : Fits d r b e s c) :
    b+c = 38 ∧ d+e = 235 ∧ r+s = 827 := by
  unfold Fits at h
  omega

-- Every integer split of the deaths is feasible given just these margins.
theorem everySplit (x : Nat) (hx : x ≤ 273) :
    ∃ d r b e s c : Nat, Fits d r b e s c ∧ d+b = x := by
  refine ⟨x - 38, 516-x, min x 38, 235-(x-38), 311+x, 38-min x 38, ?_⟩
  unfold Fits
  omega

theorem opposite :
    Fits 101 396 19 134 431 19 ∧ 120*919 < 153*819 ∧
    Fits 119 378 19 116 449 19 ∧ 138*919 > 135*819 := by
  unfold Fits
  decide

end Night
