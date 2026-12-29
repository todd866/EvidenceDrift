namespace Profile

-- Differences of two 2×2×2 event tables. The twelve edge sums
-- vanish exactly when all three pairwise event tables agree.
def invisible (a b c d e f g h : Int) : Prop :=
  a+b=0 ∧ c+d=0 ∧ e+f=0 ∧ g+h=0 ∧
  a+c=0 ∧ b+d=0 ∧ e+g=0 ∧ f+h=0 ∧
  a+e=0 ∧ b+f=0 ∧ c+g=0 ∧ d+h=0

theorem parity (a b c d e f g h : Int) :
    invisible a b c d e f g h ↔
    b = -a ∧ c = -a ∧ d = a ∧ e = -a ∧ f = a ∧ g = a ∧ h = -a := by
  unfold invisible
  omega

-- Providing one additional event count per arm suffices.
theorem complete (a b c d e f g h : Int)
    (m : invisible a b c d e f g h) (p : a=0) :
    b=0 ∧ c=0 ∧ d=0 ∧ e=0 ∧ f=0 ∧ g=0 ∧ h=0 := by
  rw [parity] at m
  omega

-- For a fixed profile the numerator of the cross-multiplied event
-- proportion difference is increasing in the first arm's displacement
-- and decreasing in the second. Negative parity exchanges the endpoints.
theorem corners (L x H M y K A B : Int)
    (lx : L ≤ x) (xh : x ≤ H) (my : M ≤ y) (yk : y ≤ K)
    (a : 0 ≤ A) (b : 0 ≤ B) :
    A*L-B*K ≤ A*x-B*y ∧ A*x-B*y ≤ A*H-B*M := by
  have h₁ := Int.mul_le_mul_of_nonneg_left lx a
  have h₂ := Int.mul_le_mul_of_nonneg_left xh a
  have h₃ := Int.mul_le_mul_of_nonneg_left my b
  have h₄ := Int.mul_le_mul_of_nonneg_left yk b
  omega

def misses : List (Bool × Bool × Bool) → Nat × Nat × Nat
  | [] => (0,0,0)
  | (x,y,z) :: rest =>
    let (a,b,c) := misses rest
    (a + (if x = z then 0 else 1), b + (if y = z then 0 else 1),
     c + (if x = y then 0 else 1))

-- Each triple is (sign in A, sign in B, one common binary prediction).
theorem unavoidable (rows : List (Bool × Bool × Bool)) :
    (misses rows).2.2 ≤ (misses rows).1 + (misses rows).2.1 := by
  induction rows with
  | nil => simp [misses]
  | cons t ts ih =>
    obtain ⟨x,y,z⟩ := t
    generalize hm : misses ts = r at ih
    obtain ⟨a,b,c⟩ := r
    simp only at ih
    cases x <;> cases y <;> cases z <;> simp [misses, hm] <;> omega

theorem thirteen (rows : List (Bool × Bool × Bool))
    (h : (misses rows).2.2 = 26) :
    13 ≤ (misses rows).1 ∨ 13 ≤ (misses rows).2.1 := by
  have := unavoidable rows
  omega

end Profile

namespace Profile

-- A binary profile of arbitrary dimension. Every collapsed table equals
-- its counterpart iff the event count differences sum to zero on each edge.
def Alternates : Nat → (List Bool → Int) → Prop
  | 0, _ => True
  | n+1, f =>
    (∀ xs, xs.length = n → f (false::xs) + f (true::xs) = 0) ∧
    (∀ b, Alternates n (fun xs => f (b::xs)))

def signed : List Bool → Int → Int
  | [], z => z
  | false::xs, z => signed xs z
  | true::xs, z => -(signed xs z)

theorem anyDimension (n : Nat) (f : List Bool → Int)
    (h : Alternates n f) (xs : List Bool) (len : xs.length = n) :
    f xs = signed xs (f (List.replicate n false)) := by
  induction n generalizing f xs with
  | zero =>
    have : xs = [] := List.eq_nil_of_length_eq_zero len
    subst xs
    rfl
  | succ n ih =>
    cases xs with
    | nil => simp at len
    | cons b xs =>
      simp only [List.length_cons, Nat.succ.injEq] at len
      rw [Alternates] at h
      have m := ih (fun ys => f (false::ys)) (h.2 false) xs len
      have edge := h.1 xs len
      cases b
      · simpa [signed, List.replicate_succ] using m
      · simp only [signed, List.replicate_succ]
        omega

end Profile
