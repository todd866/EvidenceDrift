namespace EndpointHistory

-- One cumulative binary endpoint by a common horizon.
-- The early counts can be any subsets of the endpoint counts.
def Compatible (t c a b : Nat) : Prop := a ≤ t ∧ b ≤ c

-- Sharp range for the possible excess early event count.
theorem attainable (t c : Nat) (d : Int) :
    (∃ a b : Nat, Compatible t c a b ∧ (a : Int) - b = d) ↔
    -(c : Int) ≤ d ∧ d ≤ t := by
  constructor
  · rintro ⟨a, b, ⟨ha, hb⟩, hd⟩
    omega
  · intro h
    exact ⟨d.toNat, (-d).toNat, by unfold Compatible; omega, by omega⟩

-- Each of n eventual cases can have its first event early or late.
-- Every timing pattern is erased by observing only final event status.
def history {n : Nat} (s : Fin n → Bool) (i : Fin n) : Bool × Bool :=
  (s i, true)

theorem sameEndpoint {n : Nat} (s t : Fin n → Bool) :
    (fun i => (history s i).2) = (fun i => (history t i).2) := rfl

theorem distinctHistories {n : Nat} (s t : Fin n → Bool)
    (h : history s = history t) : s = t := by
  funext i
  exact congrArg Prod.fst (congrFun h i)

-- Four latent potential-outcome cells per common population of size n.
-- t and c are hypothetical marginal event counts under treatment and control.
-- h counts events that occur only under treatment. b counts prevented events.
def Margins (n t c h b : Nat) : Prop :=
  ∃ both neither : Nat, h + both = t ∧ b + both = c ∧
    h + b + both + neither = n

theorem sharpHarm (n t c h : Nat) (ht : t ≤ n) (hc : c ≤ n) :
    (∃ b, Margins n t c h b) ↔ t - c ≤ h ∧ h ≤ min t (n - c) := by
  constructor
  · rintro ⟨b, both, neither, ha, hb, hn⟩
    omega
  · intro bound
    exact ⟨c + h - t, t - h, n - c - h, by omega⟩

theorem sameNet (n t c h b : Nat) (hm : Margins n t c h b) :
    b + t = h + c := by
  obtain ⟨_, _, _, _, _⟩ := hm
  omega

-- Row two in the culprit-only subgroup. These are hypothetical plug-in
-- marginals on a common denominator, never an imputed clinical cohort.
theorem rowRange (h : Nat) :
    (∃ b, Margins (314 * 313) (40 * 313) (68 * 314) h b) ↔ h ≤ 12520 := by
  rw [sharpHarm _ _ _ _ (by decide) (by decide)]
  omega

end EndpointHistory
