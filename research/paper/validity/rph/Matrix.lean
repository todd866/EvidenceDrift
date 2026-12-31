namespace Matrix

-- All rates in tenths of one percent. Include both rounding ties.
def shows (x n k : Nat) : Prop :=
  0 < n ∧ (2*k-1)*n ≤ 2000*x ∧ 2000*x ≤ (2*k+1)*n

-- t = severe full, f = severe without full, x = nonsevere full.
-- A subset of the new-criteria cohort can have at most 39 severe misses.
theorem narrow (t f : Nat) (h : f ≤ 39) (p : shows f (t+f) 676) :
    (t = 11 ∧ f = 23) ∨ (t = 12 ∧ f = 25) := by
  unfold shows at p
  match t with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | _ + 19 => all_goals omega

theorem conflict (t f x : Nat) (h : f ≤ 39)
    (p : shows f (t+f) 676) (q : shows x (t+x) 682) : False := by
  have := narrow t f h p
  unfold shows at q
  omega

-- Independent bound. Old full, old nonfull, new full, new nonfull.
-- Only 49 and 20 no-activation patients available in the parent cohorts.
theorem bounds (a b c d t u f : Nat)
    (total : a+b+c+d = 1311) (old : b ≤ 707+49) (new : d ≤ 316+20)
    (cap : t ≤ 43) (s : shows (a-t) a 675) (r : shows (c-u) c 682)
    (m : shows f d 76) :
    28 ≤ u ∧ f ≤ 25 ∧ 53*f ≤ 25*(u+f) := by
  unfold shows at *
  have ha : a ≤ 132 := by omega
  have hc : 87 ≤ c := by omega
  have hu : 28 ≤ u := by omega
  have hf : f ≤ 25 := by omega
  omega

-- A 5 percent screen on the nonfull pool tests a different inequality.
theorem threshold (miss other : Nat) :
    100*miss ≤ 5*(miss+other) ↔ 19*miss ≤ other := by omega

theorem crossing :
    19*17 > 297 ∧ 19*24 ≤ 586 ∧ 19*17 > 230 ∧ 19*24 > 225 ∧
    19*50 ≤ 987 ∧ 19*39 > 512 ∧ 19*50 > 43 ∧ 19*39 > 40 := by decide
end Matrix
