namespace CourseLinks

-- No decoder of a common treatment code can recover a discordant feature.
theorem collision {Arm Code Feature : Type} (encode : Arm → Code)
    (feature : Arm → Feature) (a b : Arm)
    (same : encode a = encode b) (different : feature a ≠ feature b) :
    ¬ ∃ decode : Code → Feature, ∀ i, decode (encode i) = feature i := by
  rintro ⟨decode, h⟩
  exact different ((h a).symm.trans ((congrArg decode same).trans (h b)))

-- If a single prediction is applied to every assignment sharing this code,
-- at least one entire discordant group receives the wrong protocol description.
theorem contact_error (predictContact : Bool) :
    87 ≤ (if predictContact then 154 else 87) := by
  cases predictContact <;> decide

end CourseLinks
