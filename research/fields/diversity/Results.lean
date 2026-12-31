import Field
/- Written by fields/field.py from results.tsv. Do not edit. -/
open Science

def pooledNovel : Frequency := ⟨32697301, 1960665, 18637959, 10, 105⟩
def pooledSingleton : Frequency := ⟨32697301, 5403107, 18637959, 10, 290⟩
def pooledRepeatNovel : Frequency := ⟨32697301, 602402, 18637959, 10, 32⟩
def karretjieNovel : Frequency := ⟨32697301, 578935, 10555587, 10, 55⟩
def karretjieSingleton : Frequency := ⟨32697301, 4547752, 10555587, 10, 431⟩
def karretjieRepeatNovel : Frequency := ⟨32697301, 108129, 10555587, 10, 10⟩
def namaNovel : Frequency := ⟨32697301, 632492, 10514246, 10, 60⟩
def namaSingleton : Frequency := ⟨32697301, 4504833, 10514246, 10, 428⟩
def namaRepeatNovel : Frequency := ⟨32697301, 95736, 10514246, 10, 9⟩
def guiGanaNovel : Frequency := ⟨32697301, 491543, 10649570, 10, 46⟩
def guiGanaSingleton : Frequency := ⟨32697301, 4639215, 10649570, 10, 436⟩
def guiGanaRepeatNovel : Frequency := ⟨32697301, 97282, 10649570, 10, 9⟩
def juhoansiNovel : Frequency := ⟨32697301, 548528, 10429573, 10, 53⟩
def juhoansiSingleton : Frequency := ⟨32697301, 4315691, 10429573, 10, 414⟩
def juhoansiRepeatNovel : Frequency := ⟨32697301, 106546, 10429573, 10, 10⟩
def xunNovel : Frequency := ⟨32697301, 477360, 10676563, 10, 45⟩
def xunSingleton : Frequency := ⟨32697301, 4660181, 10676563, 10, 436⟩
def xunRepeatNovel : Frequency := ⟨32697301, 91365, 10676563, 10, 9⟩

def results : List Frequency := [pooledNovel, pooledSingleton, pooledRepeatNovel, karretjieNovel, karretjieSingleton, karretjieRepeatNovel, namaNovel, namaSingleton, namaRepeatNovel, guiGanaNovel, guiGanaSingleton, guiGanaRepeatNovel, juhoansiNovel, juhoansiSingleton, juhoansiRepeatNovel, xunNovel, xunSingleton, xunRepeatNovel]

theorem hold : [pooledNovel, pooledSingleton, pooledRepeatNovel, karretjieNovel, karretjieSingleton, karretjieRepeatNovel, namaNovel, namaSingleton, namaRepeatNovel, guiGanaNovel, guiGanaSingleton, guiGanaRepeatNovel, juhoansiNovel, juhoansiSingleton, juhoansiRepeatNovel, xunNovel, xunSingleton, xunRepeatNovel].all Frequency.holds = true := by decide +kernel
