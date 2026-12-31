/- What distinguishes two situations depends on whose task is being performed. -/
namespace MoreHow

-- A context exposes one coordinate of a response profile. No verbal report is assumed.
def agrees {X C A : Type} (f : X → C → A) (seen : C → Prop) (x y : X) :=
  ∀ c, seen c → f x c = f y c

theorem unseen {C : Type} (seen : C → Prop) (k : C) (hk : ¬seen k) :
    ∃ x y : C → Prop, agrees (fun v c => v c) seen x y ∧ x k ≠ y k := by
  refine ⟨fun _ => False, fun c => c = k, ?_, by simp⟩
  intro c h
  exact propext ⟨False.elim, fun e => hk (e ▸ h)⟩

-- A code sufficient to answer every possible probe must distinguish whole profiles.
theorem sufficient {C A Code : Type} (encode : (C → A) → Code)
    (readout : Code → C → A) (faithful : ∀ x c, readout (encode x) c = x c)
    (x y : C → A) (e : encode x = encode y) : x = y := by
  funext c
  rw [← faithful x c, ← faithful y c, e]

-- A task action and a learner-specific correction need not factor through one record.
theorem cue_collision {X A M : Type} (act : X → A) (cue : X → M) (x y : X)
    (same : act x = act y) (diff : cue x ≠ cue y) :
    ¬ ∃ explain : A → M, ∀ s, explain (act s) = cue s := by
  rintro ⟨explain, h⟩
  apply diff
  rw [← h x, ← h y, same]

-- Even the learner's observed error can be identical. A diagnostic probe changes that.
inductive Gap where | notice | respond
inductive Cue where | look | adjust
def attempt : Gap → Bool → Bool
  | .notice, givenMarker => givenMarker
  | .respond, _ => false
def coach : Gap → Cue
  | .notice => .look
  | .respond => .adjust

theorem baseline :
    ¬ ∃ explain : Bool → Cue, ∀ s, explain (attempt s false) = coach s :=
  cue_collision (fun s => attempt s false) coach .notice .respond rfl (by intro e; cases e)

theorem after_probe :
    ∃ explain : Bool → Cue, ∀ s, explain (attempt s true) = coach s := by
  exact ⟨fun b => if b then .look else .adjust, by intro s; cases s <;> rfl⟩

end MoreHow
