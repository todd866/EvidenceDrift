import ClaimTransport
namespace Repair
open ClaimTransport

-- x and y are the repaired deaths with and without associated infection.
-- Hold event total 99 and row sizes 242 and 296 fixed.
def Minimal (x y : Int) : Prop :=
  0 ≤ x ∧ x ≤ 242 ∧ 0 ≤ y ∧ y ≤ 296 ∧ x + y = 99 ∧
  (x - 56).natAbs + (y - 46).natAbs = 3

theorem exhaustive (x y : Int) :
    Minimal x y ↔ 53 ≤ x ∧ x ≤ 56 ∧ y = 99 - x := by
  unfold Minimal
  omega

theorem lower_bound (x y : Int) (h : x + y = 99) :
    3 ≤ (x - 56).natAbs + (y - 46).natAbs := by omega

theorem direction (x y : Int) (h : Minimal x y) : x * 296 > y * 242 := by
  rw [exhaustive] at h
  omega

-- Pearson uncorrected statistic compared with the rational cutoff 3.84146.
def crosses (x : Int) : Prop :=
  538 * (296*x - 242*(99-x))^2 * 100000 > 384146 * 242 * 296 * 99 * 439

def projected (_ : {x : Int // 53 ≤ x ∧ x ≤ 56}) : Unit := ()

theorem threshold_lost : ¬ Exact projected (fun x => crosses x.val) := by
  intro h
  have e := (exact_iff _ _).mp h ⟨53, by decide⟩ ⟨56, by decide⟩ rfl
  unfold crosses at e
  revert e
  decide

theorem pesi_floor (age extra : Nat) (adult : age ≥ 20) :
    age + extra ≠ 7 := by omega

end Repair
