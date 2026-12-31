/- Integer counts and inequalities. Treat printed figures and their
   interpretation as premises, never as theorems about actual patients. -/
namespace Reference

-- If the additional stratum has a higher no-team proportion, the reported
-- undertriage fraction rises. Cross-products avoid floating point arithmetic.
theorem nested (u n v m : Nat) :
    (u+v)*n > u*(n+m) ↔ v*n > u*m := by
  rw [Nat.add_mul, Nat.mul_add]
  omega

-- Different injuries within one region can map to the same ISS. Toy cases
-- with no other injuries or AIS 6. Highest AIS 3, second AIS 0 vs 3.
theorem lostRegion :
    ¬ ∃ f : Nat → Prop, ∀ second : Nat, second ≤ 3 →
       (f (3*3) ↔ 15 < 3*3 + second*second) := by
  rintro ⟨f,h⟩
  have yes := (h 3 (by decide)).2 (by decide)
  have no := (h 0 (by decide)).1 yes
  exact (by decide : ¬ (15 < 3*3 + 0*0)) no

-- Undertriage percentages to nearest tenth of a percent in Table 4.
def rounded (missing total tenths : Nat) : Prop :=
  (2*tenths-1)*total ≤ 2000*missing ∧ 2000*missing < (2*tenths+1)*total

theorem uniqueCounts (i n : Nat) (hi : rounded i 470 234)
    (hn : rounded n 585 284) : i = 110 ∧ n = 166 ∧ n-i = 56 := by
  unfold rounded at *
  omega

theorem stavanger :
    (110+56)*470 > 110*(470+115) ∧ 36*110 < 31*166 := by decide

-- WA p67. The same 37 missing cases could not all count against a
-- 96.7% numerator under a denominator of at most 713.
theorem waLimit (d missed : Nat) (total : d ≤ 713) (valid : missed ≤ d)
    (report : rounded (d-missed) d 967) : missed ≤ 23 := by
  unfold rounded at report
  omega

-- A range of possible cutoffs cannot be translated as a band of positives.
def band (n : Nat) : Prop := 5000 ≤ n ∧ n ≤ 20000
theorem noSingleCutoff : ¬ ∃ t : Nat, ∀ n : Nat, (band n ↔ n ≥ t) := by
  rintro ⟨t,h⟩
  have lower := (h 15000).1 (by unfold band; omega)
  have upper := (h 25000).2 (by omega)
  unfold band at upper
  omega

-- The discrepancy in numerical units is independent of threshold choice.
theorem units : 100000*1000 = 100000000 ∧ 100000/1000 = (100 : Nat) := by decide

end Reference
