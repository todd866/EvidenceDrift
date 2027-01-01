-- Each route has a largest leg and a list of intermediate landing sizes.
def Usable (legs : Nat) (stops : List Nat) (cap floor : Nat) : Prop :=
  legs ≤ cap ∧ ∀ s ∈ stops, floor ≤ s

theorem relaxRoute {legs cap floor longer smaller : Nat} {stops : List Nat}
    (h : Usable legs stops cap floor) (hc : cap ≤ longer) (hs : smaller ≤ floor) :
    Usable legs stops longer smaller :=
  ⟨Nat.le_trans h.1 hc, fun s mem => Nat.le_trans hs (h.2 s mem)⟩

theorem necessaryLanding {R : Type} (short uses : R → Prop)
    (afterRemoval : ¬ ∃ r, short r ∧ ¬ uses r) :
    ∀ r, short r → uses r := by
  intro r h
  apply Classical.byContradiction
  intro absent
  exact afterRemoval ⟨r, h, absent⟩
