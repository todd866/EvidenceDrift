import Std

-- b changes every four slots. c changes every two.
def b (t : Nat) := (t/4)%2
def c (t : Nat) := (t/2)%2
def fifth (t q : Nat) := (b t + c t + q)%2

theorem delayed (t q : Nat) (hq : q < 2) :
    (fifth t q + b (t+2))%2 = q := by
  have key : ∀ u : Fin 8, ∀ v : Fin 2, (fifth u.val v.val + b (u.val+2))%2 = v.val := by decide
  have h := key ⟨t%8, by omega⟩ ⟨q,hq⟩
  have hb : b (t%8) = b t := by unfold b; omega
  have hc : c (t%8) = c t := by unfold c; omega
  have hs : b (t%8+2) = b (t+2) := by unfold b; omega
  unfold fifth at *
  rw [hb,hc,hs] at h
  exact h

theorem alignedTotals (xs : List Nat) (q : Nat) :
    ((xs.map b).sum + (xs.map c).sum + (xs.map (fun t => fifth t q)).sum)%2 =
    (xs.length*q)%2 := by
  induction xs with
  | nil => simp
  | cons t xs ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    unfold fifth at *
    omega

-- At least a 2.895% dog share and 8.525 risk multiple would
-- require more than 75 events under the simple common-base model.
theorem share_check : 967*2895*8525 > 75*100000*1000 := by decide
