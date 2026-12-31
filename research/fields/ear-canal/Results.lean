import Field
/- Written by fields/field.py from results.tsv. Do not edit. -/
open Science

def eastBase : Frequency := ⟨29232394, 7, 15, 10, 467⟩
def eastAll : Frequency := ⟨29232394, 11, 18, 1, 61⟩
def eastModern : Frequency := ⟨29232394, 7, 12, 1, 58⟩
def westAll : Frequency := ⟨31412053, 13, 23, 10, 565⟩
def westStrict : Frequency := ⟨31412053, 11, 23, 10, 478⟩
def westMale : Frequency := ⟨31412053, 5, 8, 10, 600⟩
def westFemale : Frequency := ⟨31412053, 3, 4, 1, 75⟩
def earlyMid : Frequency := ⟨31412053, 5, 24, 10, 208⟩
def earlyMale : Frequency := ⟨31412053, 2, 12, 10, 167⟩
def earlyFemale : Frequency := ⟨31412053, 2, 7, 10, 286⟩
def late : Frequency := ⟨31412053, 2, 21, 10, 95⟩
def eastCited : Frequency := ⟨31412053, 11, 18, 10, 688⟩

def results : List Frequency := [eastBase, eastAll, eastModern, westAll, westStrict, westMale, westFemale, earlyMid, earlyMale, earlyFemale, late, eastCited]

theorem hold : [eastBase, eastAll, eastModern, westAll, westStrict, westFemale, earlyMid, earlyMale, earlyFemale, late].all Frequency.holds = true := by decide +kernel
theorem westMale_fails : westMale.holds = false := by decide +kernel
theorem eastCited_fails : eastCited.holds = false := by decide +kernel
