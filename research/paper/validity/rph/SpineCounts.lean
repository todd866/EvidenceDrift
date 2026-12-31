namespace SpineCounts

-- Round a nonnegative per-patient mean to hundredths, accepting both ties.
def fits (n total hundredths : Nat) :=
  (2 * hundredths - 1) * n ≤ 200 * total ∧
  200 * total ≤ (2 * hundredths + 1) * n

theorem implied (a b c : Nat) (ha : fits 11 a 9)
    (hb : fits 21 b 138) (hc : fits 16 c 106) :
    a = 1 ∧ b = 29 ∧ c = 17 ∧ a + b + c = 47 := by
  unfold fits at *
  omega

def positive (xs : List Nat) := (xs.filter (fun x => decide (0 < x))).length

theorem floor_events (xs : List Nat) : positive xs ≤ xs.sum := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    cases x <;> simp [positive] at * <;> omega

theorem incompatible (xs : List Nat) (h : positive xs = 3) :
    ¬ fits 11 xs.sum 9 := by
  have := floor_events xs
  unfold fits
  omega

-- Number of events above the first two in each patient's count.
def aboveTwo (xs : List Nat) := (xs.map (fun x => x - 2)).sum
def multiple (xs : List Nat) := (xs.filter (fun x => decide (1 < x))).length

theorem decompose (xs : List Nat) :
    xs.sum = positive xs + multiple xs + aboveTwo xs := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    cases x with
    | zero => simp [positive, multiple, aboveTwo] at * <;> omega
    | succ k =>
      cases k <;> simp [positive, multiple, aboveTwo] at * <;> omega

theorem category_constraint (xs : List Nat) (p : positive xs = 27)
    (m : multiple xs = 10) (s : xs.sum = 51) : aboveTwo xs = 14 := by
  have := decompose xs
  omega

end SpineCounts
