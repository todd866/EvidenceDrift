namespace RankFrame

-- Among three treatments, each of three unordered pairs contributes one win.
-- Scores are scaled by 2000. Three upper bounds .0015, .0075 and .0085.
theorem missing (n a b c w : Nat) (hw : 0 < w) (ha : a ≤ 3*w) (hb : b ≤ 15*w) (hc : c ≤ 17*w)
    (mass : 6000*w ≤ (n-1)*(a+b+c)) : 173 ≤ n := by
  by_cases h : 173 ≤ n
  · exact h
  have bound := Nat.mul_le_mul (show n-1 ≤ 171 by omega) (show a+b+c ≤ 35*w by omega)
  omega

-- Top-rank masses per thousand. With n opponents, finishing first earns
-- n wins, and every other rank earns at most n-1.
theorem forced (p q a b n : Nat)
    (minA : n*p ≤ a) (maxB : b ≤ (n-1)*1000 + q)
    (gap : (n-1)*1000 + q < n*p) : b < a := by omega

theorem combined (a b q : Nat) (minA : 7*973 ≤ a)
    (maxB : b ≤ 6000 + q) (hq : q ≤ 8) : b < a := by omega

theorem birth (a b q : Nat) (minA : 5*897 ≤ a)
    (maxB : b ≤ 4000 + q) (hq : q ≤ 57) : b < a := by omega

-- Fix who comes first. Put the desired winner next if not already first,
-- then average all orders of remaining items. Twice the expected wins
-- times 1000 for that candidate (mass p) and a rival (mass q).
def chosen (k p : Nat) := 2*((k-1)*p + (k-2)*(1000-p))
def rival (k p q : Nat) := 2*(k-1)*q + (k-2)*p + (k-3)*(1000-p-q)

theorem pregnancy (p q : Nat) (hp : p ≤ 337) (hq : q ≤ 337) :
    rival 9 p q < chosen 9 p := by
  unfold rival chosen
  omega

theorem loss (p q : Nat) (hp : p ≤ 514) (hq : q ≤ 514) (s : p+q ≤ 1000) :
    rival 8 p q < chosen 8 p := by
  unfold rival chosen
  omega

end RankFrame
