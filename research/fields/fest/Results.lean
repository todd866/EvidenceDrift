import Field
/- Written by fields/field.py from results.tsv. Do not edit. -/
open Science

def joint : ExactTable := ⟨17012684, ⟨5, 25, 0, 19⟩, 100, 6⟩

def results : List ExactTable := [joint]

theorem hold : [joint].all ExactTable.holds = true := by decide +kernel
