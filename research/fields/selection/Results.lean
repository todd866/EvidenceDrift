import Field
/- Written by fields/field.py from results.tsv. Do not edit. -/
open Science

def older : Flow := ⟨35045113, 36, 0, 1, 11, 4, 22, 74, 54⟩
def newer : Flow := ⟨35045113, 15, 0, 0, 2, 7, 6, 30, 73⟩

def results : List Flow := [older, newer]

theorem hold : [older, newer].all Flow.holds = true := by decide +kernel
