/- Judgement and omitted context. Rates are scaled by 2180.
   u and v are means after subtracting the respective minima.
   z is the mean product after those shifts. -/
namespace Context

theorem rangeBound (u v z rs rt : Rat)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (ha : u ≤ 300)
    (hs : z ≤ rs * v) (ht : z ≤ rt * u)
    (h : 227400 ≤ z - u*v) : 1058 ≤ rs ∨ 1058 ≤ rt := by
  by_cases a : 1058 ≤ rs
  · exact Or.inl a
  by_cases b : 1058 ≤ rt
  · exact Or.inr b
  have pos : 0 < u := by
    apply Classical.byContradiction
    intro h0
    have eq : u = 0 := by grind
    rw [eq] at ht h
    grind
  have peak : u * (1058 - u) ≤ 227400 := by
    have h1 := Rat.mul_nonneg (show 0 ≤ 300-u by grind) (show 0 ≤ 758-u by grind)
    grind
  by_cases order : u ≤ v
  · have h1 := Rat.mul_lt_mul_of_pos_right (show rt < 1058 by grind) pos
    have h2 := Rat.mul_nonneg hu (show 0 ≤ v-u by grind)
    grind
  · have p : 0 < v := by
      apply Classical.byContradiction
      intro h0
      have eq : v = 0 := by grind
      rw [eq] at hs h
      grind
    have h1 := Rat.mul_lt_mul_of_pos_right (show rs < 1058 by grind) p
    have h2 := Rat.mul_nonneg (show 0 ≤ u-v by grind) (show 0 ≤ 1058-u by grind)
    grind

structure Group where
  w : Rat
  s : Rat
  t : Rat
  both : Rat

def avg (xs : List Group) (f : Group → Rat) : Rat :=
  match xs with
  | [] => 0
  | g :: tail => g.w * f g + avg tail f

theorem mono (xs : List Group) (f g : Group → Rat)
    (h : ∀ a ∈ xs, 0 ≤ a.w ∧ f a ≤ g a) : avg xs f ≤ avg xs g := by
  induction xs with
  | nil => simp only [avg]; grind
  | cons a tail ih =>
    have ha := h a (by simp)
    have step := Rat.mul_le_mul_of_nonneg_left ha.2 ha.1
    have rest := ih (by intro i hi; exact h i (by simp [hi]))
    simp only [avg]
    grind

theorem moment (xs : List Group) (f g : Group → Rat) (l m : Rat) :
    avg xs (fun a => (f a - l)*(g a - m)) =
    avg xs (fun a => f a * g a) - l * avg xs g - m * avg xs f +
      l*m * avg xs (fun _ => 1) := by
  induction xs with
  | nil => simp only [avg]; grind
  | cons a tail ih => simp only [avg, ih]; grind

theorem cap (xs : List Group) (f g : Group → Rat) (l m r : Rat)
    (h : ∀ a ∈ xs, 0 ≤ a.w ∧ f a - l ≤ r ∧ m ≤ g a) :
    avg xs (fun a => (f a - l)*(g a - m)) ≤ r * (avg xs g - m*avg xs (fun _ => 1)) := by
  induction xs with
  | nil => simp only [avg]; grind
  | cons a tail ih =>
    have ha := h a (by simp)
    have term := Rat.mul_le_mul_of_nonneg_left
      (Rat.mul_le_mul_of_nonneg_right ha.2.1 (show 0 ≤ g a - m by grind)) ha.1
    have rest := ih (by intro i hi; exact h i (by simp [hi]))
    simp only [avg]
    grind

-- Any number of strata. Group.both is a joint probability scaled by 2180².
theorem hiddenContext (xs : List Group) (l m rs rt : Rat)
    (weight : avg xs (fun _ => 1) = 1)
    (s : avg xs Group.s = 300) (t : avg xs Group.t = 1095)
    (joint : avg xs Group.both = 555900)
    (base : 0 ≤ l)
    (groups : ∀ g ∈ xs, 0 ≤ g.w ∧ l ≤ g.s ∧ g.s - l ≤ rs ∧
        m ≤ g.t ∧ g.t - m ≤ rt ∧ g.both ≤ g.s * g.t) :
    1058 ≤ rs ∨ 1058 ≤ rt := by
  have hs := cap xs Group.s Group.t l m rs (by
    intro g hg; have a := groups g hg; grind)
  have ht := cap xs Group.t Group.s m l rt (by
    intro g hg; have a := groups g hg; grind)
  have prod := mono xs Group.both (fun g => g.s*g.t) (by
    intro g hg; have a := groups g hg; grind)
  have lower (f : Group → Rat) (k : Rat) (h : ∀ g ∈ xs, k ≤ f g) : k ≤ avg xs f := by
    have aux : k * avg xs (fun _ => 1) ≤ avg xs f := by
      clear weight s t joint hs ht prod
      induction xs with
      | nil => simp only [avg]; grind
      | cons a tail ih =>
        have ha := groups a (by simp)
        have step := Rat.mul_le_mul_of_nonneg_left (h a (by simp)) ha.1
        have rest := ih (by intro g hg; exact groups g (by simp [hg]))
          (by intro g hg; exact h g (by simp [hg]))
        simp only [avg]
        grind
    grind
  have sl := lower Group.s l (by intro g hg; have a := groups g hg; grind)
  have tl := lower Group.t m (by intro g hg; have a := groups g hg; grind)
  rw [moment, s, t, weight] at hs ht
  have swap : (fun g : Group => g.t*g.s) = (fun g => g.s*g.t) := by funext g; grind
  rw [swap] at ht
  apply rangeBound (300-l) (1095-m) (avg xs (fun g => g.s*g.t) - l*1095 - m*300 + l*m)
  all_goals grind

end Context
