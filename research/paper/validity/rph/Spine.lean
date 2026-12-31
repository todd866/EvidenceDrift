/- Document audit only. Alert stable adults with suspected blunt injury,
   no other regional CT planned. Read Appendix I without an implicit
   Canadian screen. A missing mandate is not permission to clear. -/
namespace PerthAudit
inductive Route where
  | noImage | plainFirst | ct
  deriving DecidableEq

def appendix (positive : Bool) : Route :=
  if positive then .plainFirst else .noImage

def meetsText (age : Nat) (positive : Bool) (route : Route) : Prop :=
  (positive = true → route = .ct) ∧ (65 ≤ age → route ≠ .noImage)

theorem modality (age : Nat) : ¬ meetsText age true (appendix true) := by
  intro h
  have bad := h.1 rfl
  cases bad

theorem older (age : Nat) (h : 65 ≤ age) :
    ¬ meetsText age false (appendix false) := by
  intro ok
  exact ok.2 h rfl

-- A constant CT policy can satisfy both mandates. What cannot be preserved
-- without age is the distinction between the two age-trigger states.
theorem ageLost : ¬ ∃ f : Bool → Prop, ∀ age : Nat, ∀ positive : Bool,
    f positive ↔ (65 ≤ age ∨ positive = true) := by
  rintro ⟨f, hf⟩
  have old := (hf 65 false).2 (Or.inl (by decide))
  have young := (hf 64 false).1 old
  exact (by decide : ¬ (65 ≤ 64 ∨ false = true)) young

-- Even the two distinct first tests collapse to the same stored action.
def imaging : Route → Bool
  | .noImage => false
  | _ => true

theorem actionLoss : imaging (appendix true) = imaging .ct ∧
    appendix true ≠ .ct := by decide

-- Historical counts only. No assumption about sensitivity in new patients.
theorem adherenceCeiling (added : Nat) (eligible : added ≤ 37) :
    132 ≤ 169 - added := by omega
end PerthAudit
