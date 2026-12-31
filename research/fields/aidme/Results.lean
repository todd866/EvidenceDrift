import Field
/- Written by fields/field.py from results.tsv. Do not edit. -/
open Science

def exitMadrs : ExactTable := ⟨40875536, ⟨12, 42, 0, 19⟩, 1000, 12⟩
def completeEligible : ExactTable := ⟨40875536, ⟨36, 53, 18, 21⟩, 100, 15⟩
def completeEnrolled : ExactTable := ⟨40875536, ⟨36, 48, 18, 19⟩, 100, 9⟩
def allMissingFail : ExactTable := ⟨40875536, ⟨8, 42, 0, 19⟩, 100, 5⟩

def results : List ExactTable := [exitMadrs, completeEligible, completeEnrolled, allMissingFail]

theorem hold : [exitMadrs, completeEligible, completeEnrolled, allMissingFail].all ExactTable.holds = true := by decide +kernel
