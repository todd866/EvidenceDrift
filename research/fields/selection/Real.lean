import Results
open Science

def record (f : Flow) := (f.visible, f.size, f.transparentPct)
def study : Field Flow ((Nat × Nat) × Nat × Nat) Nat :=
  ⟨fun f => f.holds = true, record, Flow.regulatorPositive⟩

def alternative : Flow := { newer with missingP := 1, missingN := 5 }
theorem verdict : study.cannotAnswer (record newer) :=
  ⟨newer, alternative, by change newer.holds = true; decide, by change alternative.holds = true; decide, rfl, rfl, by decide⟩

-- Counts at three stages: all FDA-positive, published FDA-positive, positive portrayal.
def stages (f : Flow) :=
  let n := f.size - (f.missingP + f.missingN)
  ((f.regulatorPositive,f.size), (f.pp + f.pn,n), (f.pp + f.np,n))

theorem audit :
    stages older = ((37,74),(36,51),(47,51)) ∧
    stages newer = ((15,30),(15,24),(17,24)) := by decide

-- 2008 abstract counts, negative and questionable combined.
def original : Flow := ⟨18199864,37,0,1,11,3,22,74,54⟩
theorem versionDifference :
    original.holds = true ∧ original.size = older.size ∧
    original.transparentPct = older.transparentPct ∧
    original.regulatorPositive = older.regulatorPositive + 1 ∧
    stages original = ((38,74),(37,51),(48,51)) := by decide

example : ({older with missingN := 21}).holds = false := by decide
example : ({newer with transparentPct := 74}).holds = false := by decide

namespace Fluoxetine
inductive Severity | mild | moderate deriving DecidableEq
open Severity
-- Positions 23 and 24 in the two appendix tables.
def tableA := [mild, moderate]
def tableC := [moderate, mild]
def aligned := (tableA.zip tableC).filter fun x => x.1 == x.2

theorem swapped : aligned.length = 0 ∧ tableA.reverse = tableC := by decide

-- Even if one outcome changes position, a permutation alone cannot change the total.
theorem invariant (label : Severity → Nat) :
    (tableA.map label).sum = (tableC.map label).sum := by
  simp [tableA, tableC, Nat.add_comm]
end Fluoxetine

namespace PrecisionLink
-- Two independent groups. g is stored as |g| times 10^7.
-- Compare squared interval endpoints without floating point or square roots.
structure Estimate where
  absG : Nat
  se : Nat
  scale : Nat

def fits (sizes : Nat × Nat) (e : Estimate) : Bool :=
  let (a,b) := sizes
  let d := 2 * (a+b-2) * 10^14
  let num := (a+b) * d + e.absG^2 * a*b
  let den := a*b*d
  let mid := 4 * e.scale^2 * num
  0 < den && 0 < e.se && 0 < e.scale &&
    (2*e.se-1)^2 * den ≤ mid && mid < (2*e.se+1)^2 * den

-- Turner 2008 appendix A in order 21 through 25. Placebo counted once.
def fdaN := [(22,24),(181,163),(103+99+107,56),(97+97+103,48),(18,24)]
def journalN := [(22,26),(185,169),(103+99+97,56),(97+97+103,48),(18,24)]

-- Appendix C in its own printed order. FDA g for 25 is negative.
def fda : List Estimate :=
  [⟨7702243,3063701,10^7⟩,⟨2721216,1084808,10^7⟩,⟨3655864,1561895,10^7⟩,
   ⟨1180624,1453017,10^7⟩,⟨2082325,3126727,10^7⟩]
def journal : List Estimate :=
  [⟨7550544,3001881,10^7⟩,⟨2681330,1068863,10^7⟩,⟨3642578,156185,10^6⟩,
   ⟨151255,1456089,10^7⟩,⟨5151265,3170791,10^7⟩]

def candidates (ns : List (Nat × Nat)) (es : List Estimate) :=
  ns.map fun sizes => (es.zipIdx 21).filterMap fun (e,i) =>
    if fits sizes e then some i else none

def assignment := [[21],[22],[24],[23],[25]]

theorem uniqueFDA : candidates fdaN fda = assignment := by decide +kernel
theorem uniqueJournal : candidates journalN journal = assignment := by decide +kernel
end PrecisionLink

namespace OrderSensitivity
-- For independent source choices the pairwise extrema are attainable together.
-- Integer scores allow, for example, millionths of a standardized effect.
def leads (a b : Int → Prop) (gap : Int) :=
  ∃ x y, a x ∧ b y ∧ gap ≤ x-y

theorem attainable (a b : Int → Prop) (hi lo gap : Int)
    (ha : a hi) (hb : b lo) (upper : ∀ x, a x → x ≤ hi)
    (lower : ∀ y, b y → lo ≤ y) :
    leads a b gap ↔ gap ≤ hi-lo := by
  constructor
  · rintro ⟨x,y,hx,hy,h⟩
    have := upper x hx
    have := lower y hy
    omega
  · exact fun h => ⟨hi,lo,ha,hb,h⟩
end OrderSensitivity

namespace PhaseRisk
-- A and B are positive integer precisions, squared phase gap p/q.
-- Multiply both risks by B*(A+B)^2*q. The shared term is B*(A+B)*q.
def pooled (a b p q : Nat) := b*((a+b)*q) + a*(a*b*p)
def late (a b q : Nat) := (a+b)*((a+b)*q)

theorem boundary (a b p q : Nat) (ha : 0 < a) (_hb : 0 < b) (_hq : 0 < q) :
    (pooled a b p q < late a b q ↔ a*b*p < (a+b)*q) ∧
    (pooled a b p q = late a b q ↔ a*b*p = (a+b)*q) ∧
    (late a b q < pooled a b p q ↔ (a+b)*q < a*b*p) := by
  unfold pooled late
  rw [Nat.add_mul a b ((a+b)*q), Nat.add_comm (a*((a+b)*q)) (b*((a+b)*q))]
  simp only [Nat.add_lt_add_iff_left, Nat.add_right_inj, Nat.mul_lt_mul_left ha,
    Nat.mul_right_inj (Nat.ne_of_gt ha), and_self]

end PhaseRisk

namespace ArmContrast
-- Aggregate units: 1/800 MADRS point. Python checks the two lifts to
-- positive definite arm matrices, including the placebo comparisons.
structure Summary where
  magnitude : Nat
  marginalSum : Nat
  twiceCov : Nat

def variance (s : Summary) := s.marginalSum - s.twiceCov
def significant (s : Summary) : Bool :=
  decide (196^2 * variance s < 100^2 * s.magnitude^2)

def partialRecord : Field Summary (Nat × Nat) Bool :=
  ⟨fun s => s.twiceCov < s.marginalSum,
    fun s => (s.magnitude, s.marginalSum), significant⟩

theorem ambiguous : partialRecord.cannotAnswer (815, 254000) :=
  ⟨⟨815,254000,0⟩, ⟨815,254000,101440⟩,
    by change 0 < 254000; decide, by change 101440 < 254000; decide, rfl, rfl, by decide⟩

def direct : Field Summary (Nat × Nat) Bool :=
  ⟨partialRecord.possible, fun s => (s.magnitude, variance s), significant⟩

theorem sufficient (found : Nat × Nat) : direct.answers found := by
  intro x y _ _ hx hy
  have h : (x.magnitude, variance x) = (y.magnitude, variance y) := hx.trans hy.symm
  exact congrArg (fun t : Nat × Nat => decide (196^2 * t.2 < 100^2 * t.1^2)) h
end ArmContrast

namespace RemissionAudit
-- n people. Rate in tenths of a percent. Include either convention on ties.
def fits (n r k : Nat) : Prop :=
  2000*k ≤ (2*r+1)*n ∧ 2*r*n ≤ 2000*k+n

theorem fullSetImpossible (k : Nat) : ¬ fits 241 617 k ∧ ¬ fits 241 592 k := by
  unfold fits
  omega

-- Percentage margins cannot identify the overlap, even at equal sample size.
structure Outcomes where
  both : Nat
  symptomsOnly : Nat
  functionOnly : Nat
  neither : Nat

def margins (x : Outcomes) :=
  (x.both + x.symptomsOnly, x.both + x.functionOnly)

def report : Field Outcomes (Nat × Nat) Nat :=
  ⟨fun x => x.both + x.symptomsOnly + x.functionOnly + x.neither = 100,
    margins, Outcomes.both⟩

-- Illustrative worlds, not reconstructed patient data.
theorem marginsAlone : report.cannotAnswer (38,32) :=
  ⟨⟨23,15,9,53⟩, ⟨32,6,0,62⟩, rfl, rfl, rfl, rfl, by decide⟩

-- Two candidates. A gains g symptom remissions but loses l joint ones vs B.
-- w and v are reward weights. A pays extra cost c. Compare net returns.
theorem selection (s j g l w v c : Nat) :
    w*s + v*(j+l) + c < w*(s+g) + v*j ↔ v*l + c < w*g := by
  rw [Nat.mul_add, Nat.mul_add]
  omega

-- If the extra symptom reward dominates, repeated replacement increases
-- the symptom count while reducing joint remission at every feasible step.
theorem replacement (s j g l w v c n : Nat) (hn : 0 < n) (hg : 0 < g) (hl : 0 < l)
    (wins : v*l + c < w*g) :
    w*s + v*(j+l) + c < w*(s+g) + v*j ∧
    n*s < n*(s+g) ∧ n*j < n*(j+l) := by
  exact ⟨(selection s j g l w v c).mpr wins,
    (Nat.mul_lt_mul_left hn).mpr (by omega),
    (Nat.mul_lt_mul_left hn).mpr (by omega)⟩
end RemissionAudit

namespace PsychosisFollowup
-- x and y count additional successes among 13 and 12 nonparticipants.
-- Compare fractions by cross multiplication, never round a percentage.
theorem recovery (x y : Nat) (hy : y ≤ 12) :
    63 * (21 + x) ≤ 65 * (9 + y) ↔ x = 0 ∧ y = 12 := by omega

theorem functioning (x y : Nat) (hy : y ≤ 12) :
    65 * (10 + y) < 63 * (24 + x) := by omega

theorem symptomatic (x y : Nat) (hx : x ≤ 13) (hy : y ≤ 12) :
    63 * (36 + x) ≤ 65 * (34 + y) ↔ x < y := by omega
end PsychosisFollowup

namespace EconomicHorizon
-- Euros and discounted milli-QALYs, price 50 euros per milli-QALY.
-- Later quantities and cost corrections use the original valuation date.
def net (laterGain laterCost correction : Int) :=
  50 * laterGain - laterCost + correction - 27430

theorem threshold (q c r : Int) :
    0 < net q c r ↔ 27430 + c < 50*q + r := by unfold net; omega

theorem noCost (q : Int) : 0 < net q 0 0 ↔ 549 ≤ q := by unfold net; omega

-- Equal-weight illustration only, four of 168, not the fitted regression.
theorem fourCaseTie (perCase : Int) :
    168 * 27430 ≤ 4 * perCase ↔ 1152060 ≤ perCase := by omega
end EconomicHorizon

namespace HamlettRecord
-- In the four-zero scenario only 67 missing DR utilities can vary.
-- d is the symmetric shift in thousandths from each observed arm mean.
theorem month24 (d : Nat) (cap : d ≤ 208) :
    168 * (80*877 + 99*(877-d)) < 179 * (97*792 + 67*(792+d)) ↔
    110 ≤ d := by omega
end HamlettRecord

namespace TalkingTherapies
-- Each numerator can move by two, and the difference of two counts by four.
theorem robustHalf (n s r n' s' r' : Nat)
    (upper : n' ≤ n + 4) (lower : n ≤ n' + 4)
    (recovery : s ≤ s' + 2) (reliable : r' ≤ r + 2)
    (pass : n + 8 ≤ 2*s) (miss : 2*r + 8 < n) :
    n' ≤ 2*s' ∧ 2*r' < n' := by omega
end TalkingTherapies

namespace EmploymentRecord
-- Two rows (reliable recovery and complement) by three transition categories.
-- x and y are the counts of the two transitions in the first row.
def compatible (n r loss gain x y : Nat) : Prop :=
  ∃ a b c d : Nat, x + y + a = r ∧ b + c + d = n - r ∧
    x + b = loss ∧ y + c = gain ∧ a + d + loss + gain = n

theorem allAllocations (n r loss gain x y : Nat)
    (first : loss + gain ≤ r) (second : r + loss + gain ≤ n)
    (hx : x ≤ loss) (hy : y ≤ gain) :
    compatible n r loss gain x y := by
  exact ⟨r-x-y, loss-x, gain-y, n-r-(loss-x)-(gain-y), by omega⟩

theorem oppositeBalances :
    compatible 670419 301815 13559 13630 13559 0 ∧
    compatible 670419 301815 13559 13630 0 13630 := by
  constructor <;> apply allAllocations <;> decide
end EmploymentRecord

namespace Payroll
-- Units of ten pence. A causal interpretation requires bounding residual bias.
-- The empirical pre-period maximum is a proposed tolerance, not a proven bound.
theorem yearTwo (effect bias : Int) (model : effect + bias = 169)
    (cap : bias ≤ 57) : 112 ≤ effect := by omega

-- Identical observed series before treatment and identical fitted year-two
-- contrast allow opposite effects when the post-treatment bias is unrestricted.
theorem indistinguishable (pre : List Int) :
    (pre, (112 : Int) + 57) = (pre, (-10 : Int) + 179) := by rfl
end Payroll

namespace Payroll
-- Table 1. Classifying response by scheduled completion makes both errors.
-- Even if every missing label agrees with completion, errors exceed 23%.
theorem discordance (extra : Nat) (missing : extra ≤ 5000) :
    23 * 842127 < 100 * (14929 + 58830 + 79518 + 47528 + extra) ∧
    100 * (14929 + 58830 + 79518 + 47528 + extra) < 25 * 842127 := by omega
end Payroll

namespace Norway
-- Count k, reported percentage p in tenths, integer denominator n.
-- Include both ties, so exclusions are independent of tie convention.
def fits (k p n : Nat) : Prop :=
  k ≤ n ∧ (2*p-1)*n ≤ 2000*k ∧ 2000*k ≤ (2*p+1)*n

theorem symptom (n : Nat) : ¬ fits 170 624 n := by
  unfold fits
  omega

theorem incompatible2022 (n : Nat) : ¬ (fits 150 315 n ∧ fits 311 635 n) := by
  unfold fits
  omega

-- Within the benefit-recipient category the income threshold is unobserved.
-- 2020. Both signs possible for the income-only comparison.
theorem incomeOnly :
    136 * 222 < (49 + 155) * 479 ∧
    (136 + 311) * 222 > 49 * 479 := by decide
end Norway

namespace Norway
-- In a rectangular sensitivity region hold the indirect coefficient at .20
-- and take the total as 1/(5*k). Cross multiplication checks the reported
-- 2022 marginal range [-.05,.58] and the ratio k for every positive k.
theorem marginalRatio (k : Nat) (pos : 0 < k) :
    100 ≤ 58 * (5*k) ∧ 20 * (5*k) = 100 * k := by omega
end Norway

namespace PmhcValue
-- x and y are additional TAU utility above PMHC in thousandths at 24 and
-- 36 months. The 24-month knot contributes to two trapezoids. Euros.
def net (x y : Int) := 1712 - 15*(2*x+y)

theorem reversal (x y : Int) : net x y < 0 ↔ 115 ≤ 2*x+y := by
  unfold net
  omega

-- Even rounding the published catch-up net to the nearest euro cannot
-- move the threshold off 39 thousandths for equal endpoint advantages.
theorem equalKnots (d baseCents : Int)
    (lo : 171150 ≤ baseCents) (hi : baseCents ≤ 171250) :
    baseCents - 4500*d < 0 ↔ 39 ≤ d := by omega

-- If the year-one gain is retained and no later difference accrues,
-- the three-year healthcare costs still leave positive point net value.
theorem noLaterGain (net1 cost1 cost3 : Int)
    (a : 44450 ≤ net1) (b : 170950 ≤ cost1) (c : cost3 ≤ 155150) :
    60250 ≤ net1 + cost1 - cost3 := by omega
end PmhcValue

namespace GrantVisibility
-- Seven positive ratings among nine rated unpublished grants. Even counting
-- four unrated started grants as failures leaves more than twice the
-- published rate if at most 11 of 42 published grants pass.
theorem independent (unknownPass publishedPass : Nat)
    (hp : publishedPass ≤ 11) :
    2 * publishedPass * 13 < (7 + unknownPass) * 42 := by omega
end GrantVisibility

namespace ComparatorChoice
-- Four within-study differences in millionths of g. Allow half a
-- thousandth of rounding error in each summary. The largest drives the sign.
theorem omitLargest (a b c d : Int)
    (ha : -109500 ≤ a ∧ a ≤ -108500) (hb : 6500 ≤ b ∧ b ≤ 7500)
    (hc : 50500 ≤ c ∧ c ≤ 51500) (hd : 796500 ≤ d ∧ d ≤ 797500) :
    a+b+c+d > 0 ∧ a+b+c < 0 := by omega
end ComparatorChoice

namespace ScaleSelection
-- Cross multiply w*p/(w*p+q) versus p/(p+q) for p favourable and
-- q other observed scales. The gain is strict exactly in mixed cells
-- when w is greater than one. All counts are natural numbers.
theorem visibility (p q w : Nat) :
    p * (w*p+q) < w*p * (p+q) ↔ p*q < w*(p*q) := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm p (w*p), Nat.mul_assoc w p q]
  exact Nat.add_lt_add_iff_left

end ScaleSelection

namespace AgencyProbe
-- An observation can be the response to an entire menu of experiments.
-- A target is recoverable exactly when it agrees across indistinguishable worlds.
theorem identifies {W O T : Type} (obs : W → O) (target : W → T) (fallback : T) :
    (∃ readout : O → T, ∀ w, readout (obs w) = target w) ↔
    ∀ a b, obs a = obs b → target a = target b := by
  constructor
  · rintro ⟨f,h⟩ a b eq
    rw [← h a, ← h b, eq]
  · intro h
    classical
    refine ⟨fun o => if e : ∃ w, obs w = o then target (Classical.choose e)
      else fallback, ?_⟩
    intro w
    simp only [dite_eq_left (show ∃ v, obs v = obs w from ⟨w,rfl⟩)]
    exact h _ _ (Classical.choose_spec (show ∃ v, obs v = obs w from ⟨w,rfl⟩))

-- Stylised role and routine inputs. All coefficients and outputs are
-- hypothetical. The two components are always bundled in this design.
def response (role routine : Int) (x y : Int) := role*x + routine*y
def bundled (role routine : Int) := fun x => response role routine x x

theorem sameRecord (a b : Int) : bundled a b = bundled b a := by
  funext x
  exact Int.add_comm _ _

theorem noRanking : ¬ ∃ f : (Int → Int) → Prop,
    ∀ a b : Int, f (bundled a b) = (a > b) := by
  rintro ⟨f,h⟩
  have e := h 1 0
  rw [sameRecord, h] at e
  simp at e

theorem separate (a b : Int) :
    response a b 1 0 = a ∧ bundled a b 1 - response a b 1 0 = b := by
  simp [response, bundled]
  <;> omega
end AgencyProbe

namespace WorkCash
-- Reduction in hundredths of a symptom-day. Rounding two coefficients
-- to hundredths allows one unit of error. Natural weights may include zeros.
theorem weightFloor (items : List (Nat × Nat))
    (floor : ∀ pair ∈ items, 16 ≤ pair.1) :
    16 * (items.map Prod.snd).sum ≤ (items.map (fun p => p.1*p.2)).sum := by
  induction items with
  | nil => simp
  | cons p ps ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right _ (floor p (by simp)))
      (ih (fun q h => floor q (by simp [h])))
end WorkCash

namespace Niger
-- c, p, f denote published enhanced packages relative to ordinary transfers.
-- b is the unobserved core-only effect. Integer units of .001 SD.
def monotone (b c p f : Int) := 0 ≤ b ∧ b ≤ c ∧ b ≤ p ∧ c ≤ f ∧ p ≤ f
def interaction (b c p f : Int) := (f - p) - (c - b)

theorem missingCore :
    monotone 50 153 213 257 ∧ monotone 130 153 213 257 ∧
    interaction 50 153 213 257 < 0 ∧ 0 < interaction 130 153 213 257 := by
  unfold monotone interaction
  omega

-- Reported C=.15 and F-P=.04 with half-unit rounding at two decimals.
theorem robustSigns (c p f : Int) (hc : 145 ≤ c ∧ c ≤ 155)
    (hg : 35 ≤ f-p ∧ f-p ≤ 45) :
    interaction 50 c p f < 0 ∧ 0 < interaction 130 c p f := by
  unfold interaction
  omega
end Niger

namespace Kenya
-- Change when adding PM+ to cash in hundredths of an SD, favourable up.
-- Each difference of two printed coefficients can shift by .01.
theorem ranking (distress stress happiness satisfaction : Int)
    (a : -11 ≤ distress ∧ distress ≤ -9)
    (b : 6 ≤ stress ∧ stress ≤ 8)
    (c : -7 ≤ happiness ∧ happiness ≤ -5)
    (d : 16 ≤ satisfaction ∧ satisfaction ≤ 18) :
    5*distress + 2*stress + 2*happiness + satisfaction < 0 ∧
    0 < distress + 2*stress + 2*happiness + 5*satisfaction := by omega
end Kenya

namespace Nairobi
-- Same respondents and scores. Any two common thresholds produce counts
-- ordered in the same direction in both groups, including ties.
theorem cutoffImpossible (a b : Nat → Nat)
    (ha : ∀ i j, i ≤ j → a j ≤ a i) (hb : ∀ i j, i ≤ j → b j ≤ b i)
    (i j : Nat) (ai : a i = 39) (bi : b i = 59)
    (aj : a j = 33) (bj : b j = 63) : False := by
  rcases Nat.le_total i j with h|h
  · have := hb i j h
    omega
  · have := ha j i h
    omega
end Nairobi

namespace ReportingVisibility
-- Table I1. Even without the cross-tab, a minimum overlap is forced.
theorem overlap (both other : Nat) (h : both + other = 360)
    (outside : other ≤ 514 - 479) : 325 ≤ both := by omega

-- p = a/b is the assumed fraction of 'some concerns' reclassified high
-- under complete documentation in BOTH eras. The early expected rate
-- is p, the later rate (23 + 307p)/461. Compare after clearing b.
theorem tipping (a b : Nat) (_pos : 0 < b) (_bounded : a ≤ b) :
    (461*a < 23*b + 307*a ↔ 154*a < 23*b) ∧
    (461*a > 23*b + 307*a ↔ 154*a > 23*b) := by omega

-- Finite completions, holding the later unknown count fixed at 46.
-- The record contains only the counts adjudicated low, middle and high.
def seen (early later : Nat) : Nat × Nat × Nat × Nat × Nat × Nat :=
  (0, early + (53 - early), 0, 131, later + (307-later), 23)

theorem reversal :
    seen 7 46 = seen 8 46 ∧
    461 * 7 < 53 * (23 + 46) ∧
    461 * 8 > 53 * (23 + 46) := by decide
end ReportingVisibility

namespace Response329
-- With integer scores, a 50% drop ending above 8 forces baseline >=18.
theorem removed (baseline finalScore : Nat) (above : 8 < finalScore)
    (halved : 2 * finalScore ≤ baseline) : 18 ≤ baseline := by omega

-- Same people, nested endpoints. Counts of the improvement-only category
-- are fixed by the aggregate reports, even without individual histories.
theorem decomposition (drug other placebo : Nat)
    (d : 57 + drug = 60) (o : 47 + other = 55) (p : 40 + placebo = 48) :
    drug = 3 ∧ other = 8 ∧ placebo = 8 ∧
    (57*87 + 48*90) - (40*90 + 60*87) = placebo*90 - drug*87 := by omega
end Response329

namespace WorkRole
-- x and y count extra joint remitters among excluded active and placebo
-- participants under a completion preserving the observed classifications.
theorem tipping (x y : Nat) (hx : x ≤ 150) (hy : y ≤ 88)
    (erase : (284+x)*1032 ≤ (134+y)*1566) :
    54 ≤ y ∧ 258*54 + 145*x ≤ 258*y + 145 := by
  by_cases h : x ≥ 9
  · omega
  have cases : x = 0 ∨ x = 1 ∨ x = 2 ∨ x = 3 ∨ x = 4 ∨ x = 5 ∨ x = 6 ∨ x = 7 ∨ x = 8 := by omega
  rcases cases with h|h|h|h|h|h|h|h|h <;> omega

theorem sharp : (284+1)*1032 < (134+54)*1566 ∧
    (284+0)*1032 > (134+53)*1566 := by decide
end WorkRole

namespace RoleShift
-- s and t sum social and family impairment, present on both visits.
-- Work may be absent at either visit. Apply thresholds to the exact mean.
theorem strongShift (s t w v : Nat) (hw : w ≤ 10)
    (start : 14 ≤ s ∨ 21 ≤ s+w) (finish : t ≤ 6 ∨ t+v ≤ 9) :
    t+2 ≤ s := by omega

-- One feasible trajectory attains the lower bound.
theorem tight : 21 ≤ 11+10 ∧ 9+0 ≤ 9 ∧ 9+2 = 11 := by decide

-- Social and family fixed, work disappears.
theorem weakerShifts : 4*3 ≤ 6+6 ∧ 6 ≤ 3*2 ∧
    7*3 ≤ 12+9 ∧ 12 ≤ 6*2 := by decide

-- With rounding to the nearest integer, 20/3 and 10/3 map to 7 and 3.
theorem rounded : (2*(10+10)+3)/6 = 7 ∧ (2*(10+0)+3)/6 = 3 := by decide
end RoleShift

namespace ChoiceDynamics
-- Two response laws can agree along every trajectory the protocol permits.
-- States may include memory. The observer can even read the whole state.
def path {S A : Type} (step : S → A → S) (x : S) (u : Nat → A) : Nat → S
  | 0 => x
  | n+1 => step (path step x u n) (u n)

theorem samePath {S A : Type} (f g : S → A → S) (x : S) (u : Nat → A)
    (allowed : A → Prop) (protocol : ∀ n, allowed (u n))
    (agree : ∀ y a, allowed a → f y a = g y a) :
    path f x u = path g x u := by
  funext n
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [path, ih]
    exact agree _ _ (protocol n)

-- Holding access closed hides the effect of an offer, even with a full trace.
def respond (capacity state offered : Bool) : Bool := state || (capacity && offered)
theorem blind :
    path (respond true) false (fun _ => false) =
      path (respond false) false (fun _ => false) ∧
    path (respond true) false (fun _ => true) 1 ≠
      path (respond false) false (fun _ => true) 1 := by
  constructor
  · apply samePath _ _ _ _ (fun a => a = false) (fun _ => rfl)
    intro y a h
    subst a
    simp [respond]
  · decide

-- If access itself follows yesterday's performance, a false initial signal
-- can keep an otherwise responsive person from ever demonstrating capacity.
def feedback (capacity : Bool) (x : Bool) (_ : Unit) := respond capacity x x
theorem closedLoop (capacity : Bool) (n : Nat) :
    path (feedback capacity) false (fun _ => ()) n = false := by
  induction n with
  | zero => rfl
  | succ n ih => simp [path, feedback, respond, ih]
end ChoiceDynamics

namespace Pressure
-- 96 adolescents, 33 high. n under formal coercion and x high among them.
-- The two percentages are rounded to tenths of a percent.
theorem reconstruct (n x : Int) (hn : 0 < n ∧ n < 96) (hx : 0 ≤ x ∧ x ≤ n)
    (a : 1473*n ≤ 2000*x ∧ 2000*x ≤ 1475*n)
    (b : 493*(96-n) ≤ 2000*(33-x) ∧ 2000*(33-x) ≤ 495*(96-n)) :
    n = 19 ∧ x = 14 := by omega

-- Even retrospective choice of a binary label for each formal status
-- cannot classify everyone. Best accuracy and best case finding differ.
def errors (flagFormal flagOther : Bool) : Nat :=
  (if flagFormal then 5 else 14) + (if flagOther then 58 else 19)
theorem floor (a b : Bool) : 24 ≤ errors a b := by
  cases a <;> cases b <;> decide
end Pressure

namespace CulturalThreshold
-- Even granting a single common latent axis, group-specific thresholds
-- can absorb a shift of the entire response surface.
def answer {P I : Type} (level : P → Int) (cut : I → Int) (p : P) (i : I) :=
  cut i ≤ level p

theorem shift {P I : Type} (level : P → Int) (cut : I → Int) (k : Int) :
    answer (fun p => level p + k) (fun i => cut i + k) = answer level cut := by
  funext p i
  apply propext
  simp [answer]

-- A common shift within B preserves all B responses and can reverse a
-- comparison against any reference value in A. P may index entire histories.
theorem reverse {P I : Type} (level : P → Int) (cut : I → Int) (p : P) (ref : Int) :
    ∃ lo hi : Int, level p + lo < ref ∧ ref < level p + hi ∧
      answer (fun q => level q + lo) (fun i => cut i + lo) = answer level cut ∧
      answer (fun q => level q + hi) (fun i => cut i + hi) = answer level cut := by
  exact ⟨ref - level p - 1, ref - level p + 1, by omega, by omega,
    shift level cut _, shift level cut _⟩
end CulturalThreshold

namespace DecisionValue
-- Entries are integer contributions to expected utility (probabilities
-- already folded in, common units). Rows are signals, columns are actions.
def gain (a b c d : Int) := max a b + max c d - max (a+c) (b+d)

theorem useful (a b c d : Int) :
    0 < gain a b c d ↔ (a > b ∧ c < d) ∨ (a < b ∧ c > d) := by
  unfold gain
  omega

theorem unchanged (a b c d : Int) (h : a ≥ b ∧ c ≥ d) :
    gain a b c d = 0 := by
  unfold gain
  omega

-- Equally frequent groups with event rates 10% and 30%. Predicting 20%
-- throughout gives summed squared error 3200 (risk in tenths, 200 people).
-- A response costs 4 units per person and averts 10 units per event.
theorem prediction :
    10*9^2 + 90*1^2 + 30*7^2 + 70*3^2 < 40*8^2 + 160*2^2 ∧
    gain 0 (-300) 0 (-100) = 0 ∧ gain 0 (-100) 0 100 = 100 := by decide

-- A and B compete for one slot. A has zero gain, B positive gain.
-- A is selected by private net reward and B by decision value at equal cost.
theorem divergence (ra rb cost a b c d : Int) (h : ra > rb)
    (h1 : a > b) (h2 : c < d) :
    ra - cost > rb - cost ∧ gain a b c d - cost > 0 - cost := by
  have positive := (useful a b c d).mpr (Or.inl ⟨h1,h2⟩)
  omega
end DecisionValue

namespace ArmAudit
-- Common scaled units. x,y are displayed arm means, d the displayed
-- oriented difference. Bounds a,b,c account for rounding of each field.
theorem compatible (x y d realX realY a b c : Int)
    (hx : -a ≤ x - realX ∧ x - realX ≤ a)
    (hy : -b ≤ y - realY ∧ y - realY ≤ b)
    (hd : -c ≤ d - (realX - realY) ∧ d - (realX - realY) ≤ c) :
    -(a+b+c) ≤ x-y-d ∧ x-y-d ≤ a+b+c := by omega

-- Thousandths of one MADRS point, all three fields rounded to hundredths.
theorem printedPlaceboImpossible (x y : Int)
    (hx : -5 ≤ -8290 - x ∧ -8290 - x ≤ 5)
    (hy : -5 ≤ 6330 - y ∧ 6330 - y ≤ 5)
    (hd : -5 ≤ -1950 - (x-y) ∧ -1950 - (x-y) ≤ 5) : False := by
  have h := compatible _ _ _ _ _ _ _ _ hx hy hd
  omega

-- Ordered two-dose p values in ten-thousandths, alpha .05.
def rejectsAny (smaller larger : Nat) : Prop := larger ≤ 500 ∨ smaller ≤ 250
theorem populationChoice : ¬ rejectsAny 327 925 ∧ rejectsAny 79 737 := by
  unfold rejectsAny
  omega
end ArmAudit

namespace Access
-- One fixed cohort of intended starts. Adjacent counts are nested.
structure Path where
  intended : Nat
  filed : Nat
  allowed : Nat
  filled : Nat
  feasible : filled ≤ allowed ∧ allowed ≤ filed ∧ filed ≤ intended

def before : Path := ⟨100, 70, 70, 70, by decide⟩
def after : Path := ⟨100, 100, 70, 70, by decide⟩
def refusals (p : Path) := p.filed - p.allowed

theorem invisible : before.filled = after.filled ∧
    before.intended = after.intended ∧ refusals before = 0 ∧ refusals after = 30 := by decide

-- More generally any denial count up to the unfilled total is compatible.
theorem range (n f r : Nat) (h : f + r ≤ n) :
    ∃ p : Path, p.intended = n ∧ p.filled = f ∧ refusals p = r := by
  refine ⟨⟨n, f+r, f, f, by omega⟩, rfl, rfl, ?_⟩
  change f + r - f = r
  omega
end Access

namespace OtherPrescribers
-- Positive losses and replacement supplies in a two-person construction.
def restored (a b x y : Nat) := min a x + min b y

-- For any aggregate replacement up to losses, identical source totals
-- admit zero within-person restoration or the full amount.
theorem sameTotals (loss extra : Nat) (h : extra ≤ loss) :
    restored loss 0 extra 0 = extra ∧ restored loss 0 0 extra = 0 ∧
    extra + 0 = 0 + extra := by
  simp [restored, Nat.min_eq_right h]
end OtherPrescribers

namespace SharedAdvice
-- q out of n recommendations match the expert key. Inputs are rounded
-- conditional scores in thousandths, held fixed across advice mixtures.
theorem breakEven (q n : Nat) (h : q ≤ n) :
    357*n ≤ 384*q + 299*(n-q) ↔ 58*n ≤ 85*q := by omega

-- Count binary errors for one reviewer and a second reviewer recording
-- decisions on the same cases. 'both' counts joint misses; no independence assumed.
theorem jointRisk (oldBoth newBoth oldSolo newSolo : Nat)
    (better : newBoth + newSolo < oldBoth + oldSolo)
    (worse : oldBoth < newBoth) :
    newSolo < oldSolo ∧ newBoth - oldBoth < oldSolo - newSolo := by omega
end SharedAdvice

namespace SharedAdvice
-- Cells: both miss, first only, second only, neither.
theorem attainable (n a b j : Nat) :
    (∃ x y z : Nat, j+x=a ∧ j+y=b ∧ j+x+y+z=n) ↔
    (j ≤ a ∧ j ≤ b ∧ a+b ≤ n+j) := by
  constructor
  · rintro ⟨x,y,z,h1,h2,h3⟩
    omega
  · intro h
    exact ⟨a-j,b-j,n+j-(a+b),by omega,by omega,by omega⟩

theorem possibleReversal :
    (∃ x y z : Nat, 4+x=20 ∧ 4+y=20 ∧ 4+x+y+z=100) ∧
    (∃ x y z : Nat, 12+x=15 ∧ 12+y=15 ∧ 12+x+y+z=100) := by
  rw [attainable, attainable]
  decide
end SharedAdvice

namespace SharedCue
-- x and y are flip probabilities scaled to a common denominator D.
-- Left side is 4D² times the joint-flip gap for two conditionally
-- independent reviewers given a shared vs independent fair binary cue.
theorem gap (x y : Int) :
    2*(x*x+y*y) - (x+y)*(x+y) = (x-y)*(x-y) := by
  grind
end SharedCue

namespace EmDr
-- Magnitudes in units of 1/(1000*d), for any common refinement d.
-- All three standardized slopes and all three outcome correlations are negative.
theorem incompatibleFit (d a b c x y z r : Nat) (hd : 0 < d)
    (ha : 455*d ≤ a) (hb : 285*d ≤ b) (hc : 205*d ≤ c)
    (hx : 635*d ≤ x) (hy : 565*d ≤ y) (hz : 585*d ≤ z)
    (upper : r ≤ 505*d) (ols : a*x+b*y+c*z = r*(1000*d)) : False := by
  have h := Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul ha hx)
    (Nat.mul_le_mul hb hy)) (Nat.mul_le_mul hc hz)
  rw [ols] at h
  have hu := Nat.le_trans h (Nat.mul_le_mul_right (1000*d) upper)
  have pos := Nat.mul_pos hd hd
  grind

theorem dfMismatch (n df : Nat) (size : n = 62)
    (ols : n = df + 3 + 1) : df ≠ 116 := by omega
end EmDr

namespace StrokeResponse
-- Two equally sized strata, a single treatment slot per two patients.
-- Both worlds have the same treated successes (hi,lo) and the same
-- total untreated successes (hi+lo). Allocate to one whole stratum.
theorem policyReversal (hi lo n : Nat) (gap : lo < hi) (positive : 0 < lo)
    (room : hi + lo ≤ n) :
    hi + (hi+lo) > lo + 0 ∧ hi + 0 < lo + (hi+lo) ∧
    hi + lo ≤ n ∧ lo + hi ≤ n := by omega
end StrokeResponse

namespace ClinicalSubset
-- If the tabulated yes/no rows exhaust a recorded clinical item,
-- every complete record belongs to their union.
theorem missingLowerBound (complete missing yes no : Nat)
    (cohort : complete + missing = 185)
    (coverage : complete ≤ yes + no)
    (observed : yes + no = 73) : 112 ≤ missing := by omega
end ClinicalSubset

namespace CortisolROC
-- q is a percentage in tenths of a percent. Include both rounding ties.
def rounds (q x n : Nat) : Prop :=
  (2*q-1)*n ≤ 2000*x ∧ 2000*x ≤ (2*q+1)*n

theorem sensitivity (n x : Nat) (hn : 0 < n) (cap : n ≤ 33)
    (h : rounds 893 x n) : n = 28 ∧ x = 25 := by
  unfold rounds at h
  have k : x+1=n ∨ x+2=n ∨ x+3=n := by omega
  rcases k with h1 | h2 | h3 <;> omega

theorem specificity (n x y : Nat) (hn : 0 < n) (cap : n ≤ 99)
    (hx : rounds 526 x n) (hy : rounds 544 y n) :
    n = 57 ∧ x = 30 ∧ y = 31 := by
  unfold rounds at hx hy
  have diff : y = x+1 := by omega
  have k : n=53 ∨ n=54 ∨ n=55 ∨ n=56 ∨ n=57 ∨ n=58 := by omega
  rcases k with h1 | h2 | h3 | h4 | h5 | h6 <;> omega

-- Squared rank lower bound evaluated at the smallest AUC distance
-- and largest absolute correlation allowed by three-decimal rounding.
def conflict (m n delta rho : Nat) : Prop :=
  rho*rho*((m+n)*(m+n)-1) < delta*delta*12*m*n

theorem rankEndpoints (m n : Nat)
    (sizes : (m=32 ∧ n=99) ∨ (m=33 ∧ n=98) ∨ (m=28 ∧ n=57)) :
    conflict m n 455 629 ∧ conflict m n 425 625 := by
  rcases sizes with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;>
    unfold conflict <;> decide
end CortisolROC

namespace MoodScreen
-- x = prevalence times cost per missed scale-positive.
-- y = complementary prevalence times cost per false alarm.
-- Multiply both by a common denominator. Losses scaled by 40.
def best (x y loss : Nat) : Prop :=
  loss ≤ 40*x ∧ loss ≤ 7*x+3*y ∧ loss ≤ 2*x+13*y ∧
  loss ≤ 4*x+12*y ∧ loss ≤ 6*x+11*y ∧ loss ≤ 40*y

theorem none (x y : Nat) : best x y (40*x) ↔ 11*x ≤ y := by
  unfold best
  omega

theorem neural (x y : Nat) : best x y (7*x+3*y) ↔
    y ≤ 11*x ∧ x ≤ 2*y := by
  unfold best
  omega

theorem stepwise (x y : Nat) : best x y (2*x+13*y) ↔
    2*y ≤ x ∧ 2*x ≤ 27*y := by
  unfold best
  omega

theorem allFlagged (x y : Nat) : best x y (40*y) ↔ 27*y ≤ 2*x := by
  unfold best
  omega

theorem remaining (x y : Nat) (h : 0 < x+y) :
    ¬ best x y (4*x+12*y) ∧ ¬ best x y (6*x+11*y) := by
  unfold best
  omega
end MoodScreen

namespace SpotEndpoint
-- Three arms. For first events alone, the number of qualifying nonfatal
-- attempts cannot exceed the 495 nonfatal first events.
theorem excluded (a b c : Nat) (nonfatal : a+b+c ≤ 495) :
    a < 172 ∨ b < 206 ∨ c < 162 := by omega

-- Among first events, let x and y be nonqualifying events in skills
-- and usual care. For crude observed fractions only, not a hazard ratio.
theorem direction (a b x y : Nat)
    (skills : a+x = 206) (usual : b+y = 162) :
    a*6187 ≤ b*6227 ↔ 6187*x ≥ 265748 + 6227*y := by omega
end SpotEndpoint

namespace ScreenRates
-- Integer percentage in tenths with a tolerance in tenths. Include ties.
def fits (events n rate tol : Nat) : Prop :=
  2000*events ≤ 2*n*rate + tol*n ∧ 2*n*rate ≤ 2000*events + tol*n

-- Figure 4. No possible numerator, even allowing half a percentage
-- point for values ending in .0 and half a tenth for Wells.
theorem unattainable (k : Nat) :
    ¬ fits k 24 520 10 ∧ ¬ fits k 27 380 10 ∧ ¬ fits k 386 501 1 ∧
    ¬ fits k 33 320 10 ∧ ¬ fits k 28 170 10 := by
  unfold fits
  omega

theorem yawn : ¬ fits 60 178 350 10 ∧ fits 62 178 350 10 := by
  unfold fits
  omega

-- Complement 49.9% positive. Multiplying by n and rounding produces
-- the printed integer even though that integer gives 50.0%.
theorem wells : (501 * 386 + 500) / 1000 = 193 ∧
    1000 * 193 = 500 * 386 := by decide
end ScreenRates

namespace ScreenRates
-- TRIPPD Table 4, intervention. A common unweighted denominator cannot
-- produce the two marriage strata and the total. Allow rounding ties.
theorem marriage (yes no total : Nat)
    (hy : fits 44 yes 500 10) (hn : fits 54 no 290 10)
    (ht : fits 98 total 450 10) :
    272 ≤ yes + no ∧ total ≤ 220 := by
  unfold fits at *
  omega

theorem usual : fits 60 173 350 10 ∧ ¬ fits 60 178 350 10 := by
  unfold fits
  omega
end ScreenRates

namespace ScreenRates
-- TRIPPD Table 3, elevated parenting stress at 12 months. If the
-- percentages are rounded raw frequencies, bound the respondent odds
-- ratio by cross multiplication. The lower bound exceeds review OR .65.
theorem parenting (i c : Nat) (hi : fits 128 i 720 10)
    (hc : fits 117 c 740 10) :
    (177 ≤ i ∧ i ≤ 179) ∧ (158 ≤ c ∧ c ≤ 159) ∧
    87*117*(i-128) < 100*128*(c-117) ∧
    100*128*(c-117) < 94*117*(i-128) := by
  unfold fits at *
  omega

-- Same responses, opposite full-cohort ordering when all missing are
-- assigned low stress vs high stress in both groups.
theorem stress_order (i c : Nat) (hi : fits 128 i 720 10)
    (hc : fits 117 c 740 10) :
    128*233 < 117*322 ∧
    (128+(322-i))*233 > (117+(233-c))*322 := by
  unfold fits at *
  omega
end ScreenRates

namespace Ponder
-- Pointwise bound for centred components represented in common integer units.
theorem square (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have k : 0 ≤ -x := by omega
    simpa [Int.neg_mul, Int.mul_neg] using Int.mul_nonneg k k

theorem three (a b c : Int) :
    (a+b+c)*(a+b+c) ≤ 3*(a*a+b*b+c*c) := by
  have h₁ := square (a-b)
  have h₂ := square (a-c)
  have h₃ := square (b-c)
  grind

-- SDs in hundredths. Conditional on the complete-case sum-of-squares
-- bound, any SD which rounds to 50.4 is impossible.
theorem impossible (total pd pc dc : Nat)
    (ht : 105*5035^2 ≤ total)
    (hp : pd ≤ 113*955^2) (hc : pc ≤ 117*695^2) (hd : dc ≤ 112*775^2)
    (hs : total ≤ 3*(pd+pc+dc)) : False := by
  simp [Nat.pow_succ] at *
  omega
end Ponder
