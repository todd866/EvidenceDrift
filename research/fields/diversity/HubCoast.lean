namespace HubCoast
-- Conditional on the counts at the three stages.
theorem retention (near far : Nat) (hn : near = 8) (hf : far = 46) :
    near * 58 > far * 8 ∧ near * 78 > 9 * (near + far) := by omega

-- A subset cannot restore an empty stratum.
theorem gap {α : Type} (listed keep old near : α → Prop)
    (sub : ∀ x, keep x → listed x)
    (missing : ∀ x, listed x → old x → ¬ near x) :
    ∀ x, keep x → old x → ¬ near x :=
  fun x h => missing x (sub x h)
end HubCoast
