import Std

namespace ApgarInfo

-- Four times the Bernoulli information, for rational probabilities.
def fourInfo : List Rat → Rat
  | [] => 0
  | q :: qs => 4*q*(1-q) + fourInfo qs

theorem oneBound (q : Rat) : 4*q*(1-q) ≤ 1 := by
  have h : 0 ≤ (2*q-1)*(2*q-1) := by
    by_cases hq : 0 ≤ 2*q-1
    · exact Rat.mul_nonneg hq hq
    · have hn : 0 ≤ 1-2*q := by grind
      have hp := Rat.mul_nonneg hn hn
      grind
  grind

theorem matchedBound (qs : List Rat) : fourInfo qs ≤ (qs.length : Rat) := by
  induction qs with
  | nil => simp [fourInfo]
  | cons q qs ih =>
    have h := oneBound q
    simp only [fourInfo, List.length_cons]
    grind

theorem sparse (qs : List Rat) (h : qs.length ≤ 17) : fourInfo qs ≤ 17 := by
  have h1 := matchedBound qs
  have h2 : (qs.length : Rat) ≤ 17 := by exact_mod_cast h
  grind

-- At least one recorded event per informative set.
theorem countBound (ns : List Nat) (h : ∀ n ∈ ns, 0 < n) : ns.length ≤ ns.sum := by
  induction ns with
  | nil => simp
  | cons n ns ih =>
    have hn := h n (by simp)
    have ht := ih (fun x hx => h x (by simp [hx]))
    simp only [List.length_cons, List.sum_cons]
    omega

theorem incompatible (qs : List Rat) (ns : List Nat)
    (paired : qs.length = ns.length) (positive : ∀ n ∈ ns, 0 < n)
    (events : ns.sum ≤ 17)
    (required : (392/170 : Rat)^2 < fourInfo qs / 4) : False := by
  have lengthBound := countBound ns positive
  have upper := sparse qs (by omega)
  grind

#print axioms incompatible
end ApgarInfo
