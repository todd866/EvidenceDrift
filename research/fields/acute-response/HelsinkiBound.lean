import Std

def low (x : Nat) := if x < 10 then 1 else 0

-- Equivalent to (x-12)(x-13) >= 12 * low x for integer questionnaire totals.
theorem point : ∀ x : Fin 64, 25*x.val + 12*low x.val ≤ x.val*x.val + 156 := by
  decide

theorem moment (xs : List (Fin 64)) :
    25*(xs.map Fin.val).sum + 12*(xs.map (fun x => low x.val)).sum ≤
    (xs.map (fun x => x.val*x.val)).sum + 156*xs.length := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have h := point x
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    omega

-- 400*(115*Q - S²) ≤ 361*114*115 when sample SD ≤ 0.95.
-- Enumerate eleven possible sums, including all ties at the rounding limits.
theorem cap : ∀ i : Fin 11,
    (1444+i.val)*(1444+i.val)*400 + 361*114*115 + 156*115*115*400
    < (25*(1444+i.val)+12*7)*115*400 := by decide

theorem atMostSix (xs : List (Fin 64)) (n : xs.length = 115)
    (s q : Nat) (hs : (xs.map Fin.val).sum = s)
    (hq : (xs.map (fun x => x.val*x.val)).sum = q)
    (lo : 251*115 ≤ 20*s) (hi : 20*s ≤ 253*115)
    (sd : 400*115*q ≤ s*s*400 + 361*114*115) :
    (xs.map (fun x => low x.val)).sum ≤ 6 := by
  have h := moment xs
  rw [hs, hq, n] at h
  have b := cap ⟨s-1444, by omega⟩
  change (1444+(s-1444))*(1444+(s-1444))*400 + 361*114*115 + 156*115*115*400
    < (25*(1444+(s-1444))+12*7)*115*400 at b
  rw [show 1444+(s-1444) = s by omega] at b
  omega
