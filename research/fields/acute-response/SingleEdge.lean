namespace SingleEdge

-- All other terms are invariant and zero loss is attainable.
theorem exactFit {A : Type} (observed fitted : A) (loss : A → Nat)
    (zero : loss observed = 0)
    (unique : ∀ x, loss x = 0 → x = observed)
    (rest : Nat)
    (best : ∀ x, rest + loss fitted ≤ rest + loss x) :
    fitted = observed := by
  apply unique
  have h := best observed
  omega

theorem outside : 1000 * (19 * (80-6)) < 3805 * ((88-19) * 6) := by decide

end SingleEdge
