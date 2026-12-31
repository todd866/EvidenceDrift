import Std

-- Counts in a constructed population of 26,500. C takes up iff offered,
-- N never takes up. ctrlC and ctrlN are hidden within the control arm.
structure World where
  ctrlC : Nat
  ctrlN : Nat
  validC : ctrlC ≤ 16300
  validN : ctrlN ≤ 10200

def visible (w : World) :=
  (w.ctrlC + w.ctrlN, 7172, 5610) -- control total, offer C, offer N

def benefit : World := ⟨8150, 5100, by decide, by decide⟩
def harm : World := ⟨6520, 6730, by decide, by decide⟩

-- The marginal totals, receipt groups and indirect effect are unchanged.
-- Assignment effects in C go in opposite directions.
example : visible benefit = visible harm ∧
    7172 < benefit.ctrlC ∧ harm.ctrlC < 7172 ∧
    875 * 14575 ≤ 1000 * (7172 + 5610) ∧
    1000 * (7172 + 5610) < 885 * 14575 := by decide

-- An exclusion restriction for never-takers would remove this freedom.
theorem exclusion_identifies (a b : World)
    (obs : visible a = visible b) (x : a.ctrlN = 5610) (y : b.ctrlN = 5610) :
    a.ctrlC = b.ctrlC := by
  have h : a.ctrlC + a.ctrlN = b.ctrlC + b.ctrlN := congrArg Prod.fst obs
  omega

-- Even under exclusion the population and complier RRs can differ.
-- 100 compliers (40 vs 50 events), 100 never-takers (50 vs 50).
example : (40 + 50) * 50 ≠ 40 * (50 + 50 : Nat) := by decide
