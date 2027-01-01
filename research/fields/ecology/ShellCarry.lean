-- Compare effective counts by cross multiplication on the reported rows.
def effAbove (a b : List Nat) : Prop :=
  a.sum^2 * (b.map (fun x => x*x)).sum > b.sum^2 * (a.map (fun x => x*x)).sum

theorem homeAbove :
    effAbove [3660,3500,3460,1570,1480,1050,230,150,0]
             [8140,2210,380,570,13560,720,50,12,6150] := by
  unfold effAbove
  decide

-- Masses in quarter grams. Independent shifts of at most 25 percent
-- leave the clam proportion below 16% at home and above 49% on follows.
theorem clamBounds (a b c d : Nat)
    (ha : a ≤ 5*1480) (hb : b ≥ 3*13620)
    (hc : c ≥ 3*19710) (hd : d ≤ 5*12082) :
    100*a < 16*(a+b) ∧ 100*c > 49*(c+d) := by omega
