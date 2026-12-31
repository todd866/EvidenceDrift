/- PMID 42010909. Existential results on margins, not records.
  Each table is in age-major order with severity columns 13–15, 16–24 and ≥25.
  Rates use exact cross multiplication and positive denominators. -/
namespace OlderPerth

structure Group where
  n : Nat
  d : Nat
  calls : Nat
  calledDeaths : Nat
  deriving DecidableEq

def Group.add (x y : Group) : Group :=
  ⟨x.n+y.n, x.d+y.d, x.calls+y.calls, x.calledDeaths+y.calledDeaths⟩

def row (x y z : Group) : Group := (x.add y).add z

def below (x : Group) : Bool := x.calledDeaths * x.n < x.calls * x.d

def valid (x : Group) : Bool :=
  x.calledDeaths < x.calls && 0 < x.calledDeaths &&
  x.calledDeaths < x.d && x.d + x.calls < x.n + x.calledDeaths

def increasing (x y : Group) : Bool := x.calls * y.n < y.calls * x.n

def total (xs : List Group) := xs.foldl Group.add ⟨0,0,0,0⟩

def common (xs : List Group) : Bool :=
  match xs with
  | [a,b,c,d,e,f,g,h,i] =>
    xs.all valid &&
    row a b c == (⟨1101,127,679,87⟩ : Group) &&
    row d e f == (⟨914,164,431,87⟩ : Group) &&
    row g h i == (⟨534,139,189,56⟩ : Group) &&
    (row a d g).n == 648 && (row a d g).d == 23 &&
    (row b e h).n == 1093 && (row b e h).d == 108 &&
    (row c f i).n == 808 && (row c f i).d == 299 &&
    total xs == (⟨2549,430,1299,230⟩ : Group) &&
    increasing a b && increasing b c && increasing d e && increasing e f &&
    increasing g h && increasing h i &&
    increasing g d && increasing d a && increasing h e && increasing e b &&
    increasing i f && increasing f c
  | _ => false

def lo : List Group :=
  [⟨280,4,137,1⟩,⟨472,27,256,9⟩,⟨349,96,286,77⟩,
   ⟨232,9,56,1⟩,⟨392,43,202,21⟩,⟨290,112,173,65⟩,
   ⟨136,10,20,1⟩,⟨229,38,91,14⟩,⟨169,91,78,41⟩]

def hi : List Group :=
  [⟨280,4,153,3⟩,⟨472,27,290,18⟩,⟨349,96,236,66⟩,
   ⟨232,9,91,5⟩,⟨392,43,187,22⟩,⟨290,112,153,60⟩,
   ⟨136,10,40,4⟩,⟨229,38,80,14⟩,⟨169,91,69,38⟩]

def visible (xs : List Group) := xs.map fun x => (x.n,x.d)

theorem witnesses : common lo ∧ common hi ∧ visible lo = visible hi ∧
    lo.all below ∧ hi.all (fun x => x.calls * x.d < x.calledDeaths * x.n) := by
  decide

-- Even knowing all nine denominators and all nine death counts in addition
-- to the common margins does not recover the within-cell direction.
theorem noDecoder : ¬ ∃ f : List (Nat × Nat) → Bool,
    ∀ xs : List Group, common xs → f (visible xs) = xs.all below := by
  rintro ⟨f,h⟩
  have l := h lo witnesses.1
  have u := h hi witnesses.2.1
  rw [witnesses.2.2.1, u] at l
  exact (by decide : ¬ hi.all below = lo.all below) l

theorem eligibleUncalled (both onlyEligible onlyCalled neither : Nat)
    (hn : both + onlyEligible + onlyCalled + neither = 2549)
    (hc : both + onlyCalled = 1299) (he : both + onlyEligible = 2013) :
    714 ≤ onlyEligible ∧ onlyEligible ≤ 1250 ∧
    (onlyCalled = 0 → onlyEligible = 714) := by omega

-- Standardised difference scaled by 2549 and all three pairs of denominators.
def part (n c d x : Int) := n * (n*x - c*d)
def weighted (x y z : Int) :=
  part 1101 679 127 x * (431*483) * (189*345) +
  part 914 431 164 y * (679*422) * (189*345) +
  part 534 189 139 z * (679*422) * (431*483)

theorem ageRange (x y z : Int) (_hx : 0 ≤ x ∧ x ≤ 127)
    (hy : 0 ≤ y ∧ y ≤ 164) (hz : 0 ≤ z ∧ z ≤ 139)
    (h : x+y+z = 230) :
    weighted 66 164 0 ≤ weighted x y z ∧
    weighted x y z ≤ weighted 91 0 139 := by
  unfold weighted part
  omega

theorem positiveLower : weighted 66 164 0 > 0 := by decide

-- Tight bounds from aggregate counts, before making assumptions about
-- eligibility or avoidability. Death among the moderate uncalled implies
-- membership in both the 23 deaths and the uncalled moderate group.
theorem olderThreshold (uncalledMod deadMod eligibleMod eligibleOther : Nat)
    (modMax : uncalledMod ≤ 648) (deathMax : deadMod ≤ 23)
    (em : eligibleMod ≤ uncalledMod)
    (qualified : 714 ≤ eligibleMod + eligibleOther) :
    602 ≤ 1250 - uncalledMod ∧ 177 ≤ 200 - deadMod ∧
    66 ≤ eligibleOther := by omega

-- Where are the deaths? At most 23 + 108 were below ISS 25.
theorem highestBand (low mid high : Nat)
    (hl : low ≤ 23) (hm : mid ≤ 108) (sum : low + mid + high = 200) :
    69 ≤ high := by omega

-- A common Swedish alert partition would exhaust all patients in both strata.
theorem swedishGap (severeAlert otherAlert severeNoAlert : Nat)
    (overall : severeAlert + severeNoAlert = 163)
    (yes : severeAlert + otherAlert = 205) (no : severeNoAlert = 47) :
    otherAlert = 89 ∧ otherAlert ≠ 102 := by omega

end OlderPerth
