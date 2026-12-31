import Results
open Science

-- Table 1, five groups of five. Count sites by number of lists containing them.
-- A pooled site can be absent from every subgroup list.
structure Spectrum where
  zero : Nat
  one : Nat
  two : Nat
  three : Nat
  four : Nat
  five : Nat

def sites (s : Spectrum) := s.zero + s.one + s.two + s.three + s.four + s.five
def entries (s : Spectrum) := s.one + 2*s.two + 3*s.three + 4*s.four + 5*s.five
def shared (s : Spectrum) := s.three + s.four + s.five
def catalog : Field Spectrum (Nat × Nat) Bool where
  possible _ := True
  record s := (sites s, entries s)
  question s := decide (sites s ≤ 4 * shared s)

def totals := (pooledNovel.total, karretjieNovel.total + namaNovel.total +
  guiGanaNovel.total + juhoansiNovel.total + xunNovel.total)

-- A site on fewer than three lists contributes at most two entries.
theorem bound (s : Spectrum) (h : catalog.record s = totals) :
    5183207 ≤ shared s ∧ catalog.question s = true := by
  change (sites s, entries s) = (18637959,52825539) at h
  have limit : entries s ≤ 2 * sites s + 3 * shared s := by
    unfold entries sites shared
    omega
  simp [catalog] at h ⊢
  rw [h.1, h.2] at limit
  rw [h.1]
  omega

-- Feasibility at this resolution only, without imposing individual list sizes.
theorem feasible : ∃ s, catalog.record s = totals :=
  ⟨⟨0,5403107,6250609,0,1,6984242⟩, by decide⟩

theorem verdict : catalog.answers totals := by
  intro x y _ _ hx hy
  exact (bound x hx).2.trans (bound y hy).2.symm

-- Heterozygous positions per million, Table 1 versus the separate
-- comparative pipeline (p. 2945). Only compare like with like.
def genomic := [1273,1266,1275,1263,1291]
def beforeMask := 1154
def afterMask := 1106
def comparison := 1079

theorem means : rounds genomic.sum genomic.length 1 1274 = true ∧
    100 * (beforeMask - afterMask) = 64 * (beforeMask - comparison) ∧
    afterMask - comparison = 27 := by decide

-- Sensitivity in the comparative pipeline, in the same units.
theorem reversal (lossA lossB : Nat) :
    afterMask + lossA < comparison + lossB ↔ 27 + lossA < lossB := by
  unfold afterMask comparison
  omega
