import Field
/- Written by fields/field.py from results.tsv. Do not edit. -/
open Science

/-- PReDicT feedback against usual care; patients starting antidepressants; QIDS-SR-16 response at 8 weeks; Table 2 -/
def qResponse : Result := ⟨33637837, none, .or, 100, 118, 89, 156, .noDifference⟩
/-- PReDicT feedback against usual care; patients starting antidepressants; QIDS-SR-16 remission at 8 weeks; Table 2 -/
def qRemission : Result := ⟨33637837, none, .or, 100, 96, 69, 132, .noDifference⟩
/-- PReDicT feedback against usual care; patients starting antidepressants; MADRS response at 8 weeks; Table 2 -/
def mResponse : Result := ⟨33637837, none, .or, 100, 97, 73, 128, .noDifference⟩
/-- PReDicT feedback against usual care; patients starting antidepressants; MADRS remission at 8 weeks; Table 2 -/
def mRemission : Result := ⟨33637837, none, .or, 100, 102, 76, 138, .noDifference⟩

def results : List Result := [qResponse, qRemission, mResponse, mRemission]

theorem hold : [qResponse, qRemission, mResponse, mRemission].all Result.holds = true := by decide +kernel
