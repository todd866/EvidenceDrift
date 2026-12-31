namespace RankBounds

-- Each column counts opponents beaten in a strict four-way ranking.
-- Integer weights permit any finite distribution with rational masses.
structure Row where
  t : Nat
  d : Nat
  p : Nat
  r : Nat
  mass : Nat

def valid (x : Row) : Bool :=
  [0,1,2,3].all (fun k => [x.t,x.d,x.p,x.r].contains k)

def total (xs : List Row) (f : Row → Nat) :=
  (xs.map fun x => x.mass * f x).sum

def beats (x : Row) := if x.d < x.p then 1 else 0

-- The two other opponents together contribute at most two wins.
theorem envelope (xs : List Row)
    (ok : ∀ x ∈ xs, x.p ≤ 3 ∧ x.d ≤ 3 ∧ x.p ≠ x.d) :
    total xs Row.p ≤ 2 * total xs (fun _ => 1) + total xs beats ∧
    total xs beats + total xs Row.d ≤ 3 * total xs (fun _ => 1) := by
  induction xs with
  | nil => decide
  | cons a xs ih =>
    have ha := ok a (by simp)
    have rest := ih (fun x hx => ok x (by simp [hx]))
    have one : a.p ≤ 2 + beats a ∧ beats a + a.d ≤ 3 := by
      unfold beats
      split <;> omega
    have l := Nat.mul_le_mul_left a.mass one.1
    have u := Nat.mul_le_mul_left a.mass one.2
    simp only [total,List.map_cons,List.sum_cons,Nat.mul_add,Nat.mul_one] at *
    omega

theorem rounded (n p d wins : Nat)
    (hp : 1889 * (3*n) ≤ 2000*p) (hd : 1385 * (3*n) ≤ 2000*d)
    (l : p ≤ 2*n+wins) (u : wins+d ≤ 3*n) :
    1667*n ≤ 2000*wins ∧ 2000*wins ≤ 1845*n := by omega

def check (xs : List Row) (wins : Nat) : Bool :=
  xs.all valid && decide (total xs (fun _ => 1) = 1000 ∧
    total xs Row.t = 186 ∧ total xs Row.d = 2079 ∧
    total xs Row.p = 2835 ∧ total xs Row.r = 900 ∧ total xs beats = wins)

theorem sharp :
    check [⟨1,3,2,0,100⟩,⟨0,3,2,1,65⟩,⟨2,0,3,1,43⟩,⟨0,2,3,1,792⟩] 835 ∧
    check [⟨2,3,1,0,72⟩,⟨2,3,0,1,7⟩,⟨1,2,3,0,28⟩,⟨0,2,3,1,893⟩] 921 := by
  decide

-- Pixel coordinates. Allow two pixels of uncertainty at each centre
-- and each half-width. Under independent normal contrasts, squared
-- half-widths add. For correlated estimates the smallest possible
-- half-width is the absolute difference of the original half-widths.
theorem duration (p d hp hd : Nat)
    (pa : 253 ≤ p ∧ p ≤ 258) (da : 222 ≤ d ∧ d ≤ 227)
    (a : hp ≥ 37) (b : hd ≥ 45) : p < d + hp ∧ p < d + hd := by omega

theorem accuracy (d r hd hr : Nat)
    (da : 1767 ≤ d ∧ d ≤ 1771) (ra : 1786 ≤ r ∧ r ≤ 1790)
    (a : hd ≤ 80) (b : hr ≥ 116) :
    d < r ∧ r + hd < d + hr := by omega

theorem direct_accuracy (upper originX : Nat) (h : upper ≤ 1908)
    (z : 1990 ≤ originX) : upper < originX := by omega

end RankBounds
