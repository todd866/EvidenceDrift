import Std
namespace SdsWidth

-- Gains in thousandths. Allow half a displayed hundredth on each arm.
def near (x center : Int) : Prop := center - 5 ≤ x ∧ x ≤ center + 5

theorem placeboShift (p q a b : Int) (hp : near p 4460) (hq : near q 7680)
    (arms : (near a 7700 ∧ near b 7730) ∨ (near a 8380 ∧ near b 8550)) :
    a < b ∧ 3210 ≤ q - p ∧ 3030 ≤ (a-p) - (b-q) := by
  unfold near at *
  omega

-- Each tuple is (left, right, divisor) in hundredths of reported benefit.
def bands : List (Int × Int × Int) :=
  [(-4,88,1),(-60,342,3),(-129,305,3),(-22,419,3),
   (0,280,3),(-7,52,1),(-23,66,1)]

theorem halfPoint : bands.all (fun (l,h,k) =>
    decide (l > -50*k ∧ l ≤ 0 ∧ 50*k ≤ h)) = true := by decide
theorem onePoint : (bands.filter (fun (_,h,k) => decide (100*k ≤ h))).length = 3 := by decide
end SdsWidth
