namespace ScrewCounts

-- Positive patient counts per construct stratum. The remaining patients have zero.
abbrev Block := Nat × Nat × List Nat

def summary (bs : List Block) :=
  (bs.map (fun (k,n,v) => (k,n,v.sum)), (bs.map (fun b => b.2.2.length)).sum)

def valid (bs : List Block) : Bool :=
  bs.all fun (k,n,v) => decide (v.length ≤ n) &&
    v.all fun x => decide (0 < x ∧ x ≤ k)

def high (bs : List Block) :=
  ((bs.flatMap (fun b => b.2.2)).filter (fun x => decide (x ≥ 3))).length

def m₁ : List Block := [(8,21,[2,2,2,2,1,1,1]),(10,3,[2,1]),
  (12,24,3 :: List.replicate 10 2)]
def o₁ : List Block := [(4,1,[1]),(6,2,[1]),(8,14,[4,4,4,3,1,1,1,1,1]),
  (10,1,[2]),(12,8,[5,4,4,4]),(16,1,[])]
def m₂ : List Block := [(8,21,List.replicate 11 1),(10,3,[3]),
  (12,24,[4,3,3,3,3,3,3,1])]
def o₂ : List Block := [(4,1,[1]),(6,2,[1]),(8,14,[3,3,2,2,2,2,2,2,1,1]),
  (10,1,[2]),(12,8,[8,8,1]),(16,1,[])]

-- Only integer constraints here. The normal approximation is checked separately.
theorem collision :
    valid m₁ ∧ valid o₁ ∧ valid m₂ ∧ valid o₂ ∧
    summary m₁ = ([(8,21,11),(10,3,3),(12,24,23)],20) ∧
    summary o₁ = ([(4,1,1),(6,2,1),(8,14,20),(10,1,2),(12,8,17),(16,1,0)],16) ∧
    summary m₁ = summary m₂ ∧ summary o₁ = summary o₂ ∧
    27 * high m₁ < 48 * high o₁ ∧ 27 * high m₂ > 48 * high o₂ := by decide

end ScrewCounts
