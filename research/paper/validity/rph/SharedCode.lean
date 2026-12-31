namespace SharedCode

-- Every field has a distinct role even when two values coincide.
structure Call where
  identity : Nat
  location : Nat
  indicated : Nat
  understood : Nat
  requested : Nat
  deriving DecidableEq

def short (c : Call) := (c.identity,c.indicated,c.understood,c.requested)

-- A receiver can infer location from identity on the agreed domain.
def decode (track : Nat → Nat) (s : Nat × Nat × Nat × Nat) : Call :=
  ⟨s.1,track s.1,s.2.1,s.2.2.1,s.2.2.2⟩

theorem omission_exact (track : Nat → Nat) (c : Call) :
    decode track (short c) = c ↔ track c.identity = c.location := by
  cases c
  simp [decode, short]

-- A confirmation can reproduce the same mistaken interpretation.
def mismatch (c : Call) (issued : Nat) := c.understood ≠ issued
def collapsed (c : Call) := (c.identity,c.location,c.indicated,c.requested)

theorem lost_check : ∃ a b : Call, collapsed a = collapsed b ∧
    ¬ mismatch a 5000 ∧ mismatch b 5000 := by
  exact ⟨⟨1,2,5000,5000,8000⟩,⟨1,2,5000,4000,8000⟩,by simp [collapsed, mismatch]⟩

-- A shared code can preserve the decision even if it discards other state.
def Enough {W M A : Type} (send : W → M) (act : W → A) :=
  ∀ x y, send x = send y → act x = act y

theorem local_context {W M C A : Type} (send : W → M) (context : W → C)
    (act : W → A) (read : M → C → A)
    (ok : ∀ w, read (send w) (context w) = act w) :
    Enough (fun w => (send w,context w)) act := by
  intro x y h
  have hm := congrArg Prod.fst h
  have hc := congrArg Prod.snd h
  change send x = send y at hm
  change context x = context y at hc
  rw [← ok x, ← ok y, hm, hc]

-- Coordination game. Each agent chooses an ordering. A role mismatch
-- has a cost even if either common ordering works perfectly.
def decodePair (swap : Bool) (p : Nat × Nat) := if swap then p.swap else p

theorem convention (s r : Bool) :
    (∀ p, decodePair r (decodePair s p) = p) ↔ s = r := by
  constructor
  · intro h
    have e := h (0,1)
    cases s <;> cases r <;> simp [decodePair] at e ⊢
  · rintro rfl p
    cases s <;> simp [decodePair]

theorem rehearsal_blind (s r : Bool) (n : Nat) :
    decodePair r (decodePair s (n,n)) = (n,n) := by
  cases s <;> cases r <;> rfl

-- Sorted secondary scores. At zero-based index i the score is four
-- exactly when i lies in the suffix of complete records.
def suffix (n count : Nat) (score : Nat → Nat) :=
  ∀ i, i < n → (score i = 4 ↔ n ≤ i + count)

theorem control (a b : Nat → Nat) (x y : Nat)
    (ha : suffix 274 x a) (hb : suffix 234 y b)
    (aMed : a 136 + a 137 = 8) (bMed : b 116 + b 117 = 6)
    (lowerCap : a 136 ≤ 4) (cap : a 137 ≤ 4) (sortedB : b 116 ≤ b 117) :
    x ≥ 138 ∧ y ≤ 117 ∧ x * 234 > y * 274 := by
  have ax := ha 136 (by decide)
  have byy := hb 116 (by decide)
  omega
end SharedCode

namespace SharedCode

-- A sender changes order once. Count failures on encounters where
-- observed and intended values differ. Equal pairs contribute zero.
def errors (s : Bool) (peers : List Bool) (p : Nat × Nat) :=
  (peers.filter fun r => decide (decodePair r (decodePair s p) ≠ p)).length

theorem adoption (peers : List Bool) (a b cost : Nat) (h : a ≠ b) :
    errors true peers (a,b) + cost < errors false peers (a,b) ↔
      (peers.filter (fun r => !r)).length + cost < (peers.filter id).length := by
  have e : (fun r => decide (decodePair r (decodePair true (a,b)) ≠ (a,b))) =
      (fun r : Bool => !r) := by
    funext r
    cases r <;> simp [decodePair,h,Ne.symm h]
  have f : (fun r => decide (decodePair r (decodePair false (a,b)) ≠ (a,b))) =
      (id : Bool → Bool) := by
    funext r
    cases r <;> simp [decodePair,h,Ne.symm h]
  unfold errors
  rw [e,f]

-- Both the public signal and an assessment local to the receiver matter.
def escalate (state : Bool × Bool) := state.1 && state.2
theorem complementary :
    ¬ Enough Prod.fst escalate ∧ ¬ Enough Prod.snd escalate ∧
    Enough (fun x : Bool × Bool => (x.1,x.2)) escalate := by
  refine ⟨fun h => ?_,fun h => ?_,fun x y h => congrArg escalate h⟩
  · have e := h (true,false) (true,true) rfl
    simp [escalate] at e
  · have e := h (false,true) (true,true) rfl
    simp [escalate] at e
end SharedCode
