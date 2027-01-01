import Std

namespace YaoAll

/- Work in integers after clearing a common denominator. Each list can
   be a different subgroup of the same synthetic population. -/
structure Point where
  x : Int
  c : Int
  h : Int

def total (f : Point → Int) (xs : List Point) := (xs.map f).sum

theorem sameMoments (xs : List Point)
    (h0 : total (fun a => a.h) xs = 0)
    (hc : total (fun a => a.c * a.h) xs = 0)
    (hx : total (fun a => a.x * a.h) xs = 0) :
    total (fun a => a.c + a.h) xs = total (fun a => a.c - a.h) xs ∧
    total (fun a => (a.c + a.h)^2) xs = total (fun a => (a.c - a.h)^2) xs ∧
    total (fun a => a.x * (a.c + a.h)) xs =
      total (fun a => a.x * (a.c - a.h)) xs := by
  have diff (f g u : Point → Int) (k : Int)
      (step : ∀ a, f a - g a = k * u a) (ys : List Point) :
      total f ys - total g ys = k * total u ys := by
    induction ys with
    | nil => simp [total]
    | cons a ys ih =>
      simp only [total, List.map_cons, List.sum_cons] at ih ⊢
      have := step a
      grind
  refine ⟨?_, ?_, ?_⟩
  · apply Int.sub_eq_zero.mp
    exact (diff _ _ (fun a => a.h) 2 (by intro a; grind) xs).trans (by rw [h0]; simp)
  · apply Int.sub_eq_zero.mp
    exact (diff _ _ (fun a => a.c * a.h) 4 (by intro a; grind) xs).trans (by rw [hc]; simp)
  · apply Int.sub_eq_zero.mp
    exact (diff _ _ (fun a => a.x * a.h) 2 (by intro a; grind) xs).trans (by rw [hx]; simp)
end YaoAll
