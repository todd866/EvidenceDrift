import Std

namespace AiticReaders

-- Each pair records two binary recall decisions on a known cancer.
def bit (b : Bool) : Nat := if b then 1 else 0

def hits (xs : List (Bool × Bool)) (f : Bool → Bool → Bool) : Nat :=
  (xs.map (fun p => bit (f p.1 p.2))).sum

-- Twice the expected number retained by a fair choice of one slot per
-- exam. Only the marginal selection probabilities matter for the mean.
theorem sumSlots (xs : List (Bool × Bool)) :
    hits xs (fun a _ => a) + hits xs (fun _ b => b) =
    hits xs (fun a b => a || b) + hits xs (fun a b => a && b) := by
  unfold hits
  induction xs with
  | nil => simp
  | cons p xs ih =>
    rcases p with ⟨a,b⟩
    cases a <;> cases b <;> simp [bit] at * <;> omega

-- Within the 54 exclusive detections, intersection is forced by slot totals.
theorem exclusive (xs : List (Bool × Bool))
    (u : hits xs (fun a b => a || b) = 54)
    (l : hits xs (fun a _ => a) = 35)
    (r : hits xs (fun _ b => b) = 36) :
    hits xs (fun a b => a && b) = 17 := by
  have h := sumSlots xs
  omega

-- Keep the 144 dual recalls among shared detections fixed and vary
-- only the exclusive overlap. At least 24 are needed to match 198 in mean.
theorem breakEven (d : Nat) : 2 * 198 ≤ 228 + 144 + d ↔ 24 ≤ d := by
  omega

end AiticReaders
