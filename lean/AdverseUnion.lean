/- The numbers in a row count people with a binary event. Adding a new
   event partitions the arm into shared, new only, previous only, neither.
   No independence assumption is used. -/
namespace AdverseUnion

def placed (n : Nat) : List Nat → Nat → Prop
  | [], u => u = 0
  | k :: ks, u =>
    ∃ prev shared fresh old outside : Nat,
      placed n ks prev ∧ k = shared + fresh ∧ prev = shared + old ∧
      u = shared + fresh + old ∧ n = u + outside

def largest : List Nat → Nat
  | [] => 0
  | k :: ks => max k (largest ks)

theorem largest_le (ks : List Nat) : largest ks ≤ ks.sum := by
  induction ks with
  | nil => simp [largest]
  | cons k ks h => simp only [largest, List.sum_cons]; omega

theorem sharp (n : Nat) (ks : List Nat) (u : Nat) :
    placed n ks u ↔ largest ks ≤ u ∧ u ≤ min n ks.sum := by
  induction ks generalizing u with
  | nil => simp [placed, largest]
  | cons k ks ih =>
    simp only [placed, largest, List.sum_cons]
    constructor
    · rintro ⟨prev, shared, fresh, old, outside, hp, he, hv, hu, hn⟩
      have := (ih prev).mp hp
      omega
    · intro h
      let prev := min u ks.sum
      have prevBound := largest_le ks
      have hp : placed n ks prev := (ih prev).mpr (by unfold prev; omega)
      refine ⟨prev, k + prev - u, u - prev, u - k, n - u, hp, ?_⟩
      unfold prev
      omega

abbrev Arm := Nat × List Nat
def total : List Arm → Nat → Prop
  | [], u => u = 0
  | (n, ks) :: xs, u => ∃ a b, placed n ks a ∧ total xs b ∧ u = a+b

def lo (xs : List Arm) := (xs.map (fun x => largest x.2)).sum
def hi (xs : List Arm) := (xs.map (fun x => min x.1 x.2.sum)).sum

theorem lo_cons (x : Arm) (xs : List Arm) :
    lo (x :: xs) = largest x.2 + lo xs := by simp [lo]
theorem hi_cons (x : Arm) (xs : List Arm) :
    hi (x :: xs) = min x.1 x.2.sum + hi xs := by simp [hi]

theorem bounds_ordered (xs : List Arm) (valid : ∀ x ∈ xs, largest x.2 ≤ x.1) :
    lo xs ≤ hi xs := by
  induction xs with
  | nil => simp [lo, hi]
  | cons x xs h =>
    have small := valid x (by simp)
    have sub := largest_le x.2
    have rem := h (fun z hz => valid z (List.mem_cons_of_mem _ hz))
    rw [lo_cons, hi_cons]
    omega

theorem arms (xs : List Arm) (valid : ∀ x ∈ xs, largest x.2 ≤ x.1) (u : Nat) :
    total xs u ↔ lo xs ≤ u ∧ u ≤ hi xs := by
  induction xs generalizing u with
  | nil => simp [total, lo, hi]
  | cons x xs ih =>
    obtain ⟨n, ks⟩ := x
    have one : largest ks ≤ n := valid (n,ks) (by simp)
    have tail : ∀ x ∈ xs, largest x.2 ≤ x.1 :=
      fun x hx => valid x (List.mem_cons_of_mem _ hx)
    have sumBound := largest_le ks
    have ordered := bounds_ordered xs tail
    rw [total, lo_cons, hi_cons]
    dsimp only
    constructor
    · rintro ⟨a,b,pa,pb,hu⟩
      have ha := (sharp _ _ _).mp pa
      have hb := (ih tail b).mp pb
      omega
    · intro h
      let a := min (min n ks.sum) (u - lo xs)
      refine ⟨a,u-a,(sharp _ _ _).mpr ?_, (ih tail _).mpr ?_, ?_⟩ <;> unfold a <;> omega

def a : List Arm := [(60,[5,21,4,5]),(52,[14,7,21]),(90,[3,23,8]),
  (190,[14,2,2,5]),(60,[36,0,5]),(110,[17,2])]
def b : List Arm := [(60,[12,26,10,10]),(52,[20,15,20]),(90,[23,30,0]),
  (190,[17,4,17,7]),(60,[33,1,1]),(110,[19,13])]

theorem ranges (u v : Nat) :
    (total a u ∧ total b v) ↔
    (132 ≤ u ∧ u ≤ 194) ∧ (145 ≤ v ∧ v ≤ 275) := by
  rw [arms a (by decide), arms b (by decide)]
  rfl

theorem either_order :
    (∃ u v, (total a u ∧ total b v) ∧ u < v) ∧
    (∃ u v, (total a u ∧ total b v) ∧ v < u) :=
  ⟨⟨132,275,(ranges _ _).mpr (by decide),by decide⟩,
   ⟨194,145,(ranges _ _).mpr (by decide),by decide⟩⟩

#print axioms sharp
#print axioms arms
#print axioms either_order
end AdverseUnion
