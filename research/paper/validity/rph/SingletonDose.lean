namespace SingletonDose

-- Trial effects are expressed on a common integer grid.
variable {Trial : Type}

def predict (low : Trial → Bool) (base dose : Int)
    (residual : Trial → Int) (t : Trial) : Int :=
  base + (if low t then dose else 0) + residual t

theorem confounded [DecidableEq Trial] (low : Trial → Bool) (s : Trial)
    (h : ∀ t, low t = true ↔ t = s)
    (base dose k : Int) (r : Trial → Int) :
    predict low base (dose+k) (fun t => if t = s then r t - k else r t) =
    predict low base dose r := by
  funext t
  by_cases e : t = s <;> simp [predict, h, e] <;> omega

-- A within-trial comparison under a shared additive residual breaks this symmetry.
theorem paired (base dose residual : Int) :
    (base + dose + residual) - (base + residual) = dose := by omega

end SingletonDose
