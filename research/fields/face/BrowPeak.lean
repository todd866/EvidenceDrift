-- Scaled lower and upper bounds on two peaks and two onset readings.
theorem orderingSurvives (peakA peakB onsetA onsetB loA hiB loB hiA : Nat)
    (pa : loA ≤ peakA) (pb : peakB ≤ hiB)
    (oa : onsetA ≤ hiA) (ob : loB ≤ onsetB)
    (p : hiB < loA) (o : hiA < loB) :
    peakB < peakA ∧ onsetA < onsetB := by
  omega
