import Std

-- Each missing coordinate is uniquely determined by the other three
-- and the desired difference. Rearrange the two banks to put it last.
def rel (a b c d : Int) := (a + b - c - d) % 11

theorem uniqueLast (a b c r : Int) (hr : 0 ≤ r ∧ r < 11) :
    ∃ d : Int, 0 ≤ d ∧ d < 11 ∧ rel a b c d = r ∧
      ∀ e : Int, 0 ≤ e → e < 11 → rel a b c e = r → e = d := by
  refine ⟨(a + b - c - r) % 11, ?_⟩
  unfold rel
  refine ⟨by omega, by omega, by omega, ?_⟩
  intro e he he2 eq
  omega

def err (r goal : Int) := (r - goal + 5) % 11 - 5
def move (r goal : Int) :=
  if err r goal > 0 then r-1 else if err r goal < 0 then r+1 else r

theorem recover (r goal : Int) :
    (err (move r goal) goal).natAbs = (err r goal).natAbs - 1 := by
  unfold move err
  split <;> try split
  all_goals omega
