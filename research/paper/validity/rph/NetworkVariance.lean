namespace NetworkVariance

def sq (xs : List Nat) := (xs.map (fun x => x*x)).sum

-- List entries are positive counts. Zeros do not change either sum.
theorem bound (xs : List Nat) (h : ∀ x ∈ xs, 0 < x) :
    3 * xs.sum ≤ sq xs + 2 * xs.length ∧
    5 * xs.sum ≤ sq xs + 6 * xs.length := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    have hx := h x (by simp)
    have hi := ih (fun y hy => h y (by simp [hy]))
    have one : 3*x ≤ x*x+2 ∧ 5*x ≤ x*x+6 := by
      by_cases small : x < 5
      · have : x = 1 ∨ x = 2 ∨ x = 3 ∨ x = 4 := by omega
        rcases this with rfl | rfl | rfl | rfl <;> decide
      · have := Nat.mul_le_mul_right x (show 5 ≤ x by omega)
        omega
    simp only [sq, List.map_cons, List.sum_cons, List.length_cons] at *
    omega

-- All 20 affected MIS patients. In open surgery the 4-, 6- and
-- 10-screw strata force counts 1,1,2. The 16-screw stratum has none.
-- The 8- and 12-screw strata have 13 affected, sharing 37 misplacements.
theorem floors (m o : List Nat)
    (pm : ∀ x ∈ m, 0 < x) (po : ∀ x ∈ o, 0 < x)
    (lm : m.length = 20) (lo : o.length = 13)
    (sm : m.sum = 37) (so : o.sum = 37) :
    sq m ≥ 71 ∧ sq o + 6 ≥ 113 := by
  have := (bound m pm).1
  have := (bound o po).2
  omega

-- Cross-multiplied arm variance bounds. Inputs are sum of squares.
theorem variance (a b : Nat) (ha : a ≥ 71) (hb : b ≥ 113) :
    10000*48*(486*486*a + 37*37*5100) ≥
      354*47*275991769 + 10000*48*(2*486*37*394) ∧
    10000*27*(250*250*b + 41*41*2492) ≥
      448*26*73427761 + 10000*27*(2*250*41*394) := by omega

-- Inputs in ten-thousandths of log-odds variance. The lower bound
-- 0.1179 on retained extra variance is an external sensitivity premise.
theorem crosses (m o e : Nat) (hm : m ≥ 354) (ho : o ≥ 448) (he : e ≥ 1179) :
    196^2 * (m+o+e) > 868^2 * 100 := by
  simp only [show (196:Nat)^2 = 38416 by decide]
  omega

end NetworkVariance
