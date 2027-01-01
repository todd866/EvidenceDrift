import Std

namespace ColonTime

-- Weight in parts per ten thousand, common to both arms. The missing
-- contribution can vary by person and day. Cross multiply the two means.
theorem fiveYears (w x y : Int) (hw : w ≤ 10000)
    (hx : 0 ≤ x) (hy : y ≤ 1437 * 10000) :
    315 * (394274 * 10000 + 45198 * w + x) >
      304 * (336616 * 10000 + 83934 * w + y) + 10598 * 304 * 315 * 100 := by
  omega

theorem firstYear (w : Int) :
    315 * (102326 * 10000 + 4988 * w) > 304 * (99682 * 10000 + 12237 * w) ↔
      2148828 * w < 1929362 * 10000 := by omega

-- Each day's weighted contrast lies between zero and that day's raw
-- contrast. A lower envelope therefore works for every common schedule.
theorem envelope {A : Type} (raw weighted : A → Int)
    (h : ∀ i, min 0 (raw i) ≤ weighted i) (days : List A) :
    (days.map (fun i => min 0 (raw i))).sum ≤ (days.map weighted).sum := by
  induction days with
  | nil => simp
  | cons i days ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Int.add_le_add (h i) ih

-- Units are cross-multiplied person-days. The more adverse of the
-- two integer envelopes is used here. Missing observations favour control.
theorem clockBound (z : Int) (hz : -11290463 ≤ z) :
    100 * (315 * 394274 - 304 * (336616 + 1437) + z) >
        10586 * 304 * 315 := by omega

#print axioms envelope
#print axioms clockBound
#print axioms fiveYears
#print axioms firstYear
end ColonTime
