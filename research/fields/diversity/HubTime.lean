namespace HubTime

-- One age band, scores in scaled integer units.
theorem split (rows : List (Int × Int)) (m : Int) :
    (rows.map (fun p => p.1 * p.2)).sum =
    (rows.map (fun p => p.1 * (p.2 - m))).sum +
    (rows.map (fun p => p.1)).sum * m := by
  induction rows with
  | nil => simp
  | cons p rest ih =>
    simp only [List.map_cons, List.sum_cons, Int.add_mul]
    rw [Int.mul_sub]
    omega

end HubTime
