import Std
-- If a path is submerged, raising the water cannot disconnect that path.
def linked (paths : List (List Int)) (level : Int) : Prop :=
  ∃ path ∈ paths, ∀ bed ∈ path, bed ≤ level

theorem higher (paths : List (List Int)) (a b : Int) (ab : a ≤ b)
    (openAt : linked paths a) : linked paths b := by
  obtain ⟨p, hp, room⟩ := openAt
  exact ⟨p, hp, fun x hx => Int.le_trans (room x hx) ab⟩
