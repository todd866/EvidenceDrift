import Std
namespace FastMissing

/- Counts partitioned by whether a person has a clinician assessment
   and whether the patient-reported primary outcome is present. -/
theorem missing_lower (both patientOnly clinicianOnly patient clinician : Nat)
    (hp : patient = both + patientOnly)
    (hc : clinician = both + clinicianOnly) :
    clinician - patient ≤ clinicianOnly := by omega

theorem nested_witness (patient clinician : Nat) (h : patient ≤ clinician) :
    ∃ both patientOnly clinicianOnly : Nat,
      patient = both + patientOnly ∧ clinician = both + clinicianOnly ∧
      clinicianOnly = clinician - patient := by
  exact ⟨patient, 0, clinician - patient, by omega, by omega, rfl⟩

/- All possible completions of the six absent answers on returned forms.
   Cross multiply ten times the difference in proportions against one. -/
theorem returned_margin (a b : Nat) (ha : a ≤ 1) (hb : b ≤ 5) :
    10 * ((13 + b) * 108) < 121 * 108 + 10 * ((11 + a) * 121) := by
  omega

end FastMissing
