import Field
/- Written by fields/field.py from results.tsv. Do not edit. -/
open Science

/-- FSH 150 IU a day from day 4 with an antagonist against FSH 150 IU a day after long agonist suppression; women with a high response; live birth, one retrieval with its frozen embryos; PMC7902993 Figure 6 -/
def casano : Result := ⟨23086704, some ⟨60, 205, 63, 207⟩, .rr, 100, 96, 72, 129, .noDifference⟩
/-- FSH 100 IU a day against FSH 150 IU a day; women with a high response; live birth, first cycle with its frozen embryos; PMC7902993 Figure 6 -/
def oudshoorn : Result := ⟨29121269, some ⟨91, 253, 104, 266⟩, .rr, 100, 92, 74, 115, .noDifference⟩
/-- FSH 100 IU a day against FSH 150 IU a day; women with a high response; live birth within 18 months; the trial's own abstract, and its Table II -/
def oudshoorn18 : Result := ⟨29121269, some ⟨169, 255, 185, 266⟩, .rr, 100, 95, 85, 107, .noDifference⟩
/-- FSH 150 IU a day from day 5 with an antagonist, one embryo at a time against FSH 150 IU a day after long agonist suppression, two embryos at a time; women with a normal response; live birth within a year; PMC7902993 Figure 6 -/
def heijnen : Result := ⟨17336650, some ⟨92, 205, 102, 199⟩, .rr, 100, 88, 71, 107, .noDifference⟩
/-- letrozole, FSH 150 IU on days 4 and 6 and from day 8, and an antagonist against FSH 300 IU a day after long agonist suppression; women with a poor response; live birth, one retrieval with its frozen embryos; PMC7902993 Figure 6 -/
def liu : Result := ⟨32211953, some ⟨19, 97, 17, 94⟩, .rr, 100, 108, 60, 195, .noDifference⟩
/-- FSH 150 IU a day against FSH 225 or 450 IU a day; women with a poor response; live birth within 18 months; PMC7902993 Figure 6 -/
def vanTilborg : Result := ⟨29121326, some ⟨117, 261, 106, 250⟩, .rr, 100, 106, 87, 129, .noDifference⟩

def results : List Result := [casano, oudshoorn, oudshoorn18, heijnen, liu, vanTilborg]

theorem hold : [casano, oudshoorn, oudshoorn18, heijnen, liu, vanTilborg].all Result.holds = true := by decide +kernel
