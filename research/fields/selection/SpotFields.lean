namespace SpotFields

-- (assigned to skills, site), in failure order. No ties or censoring.
abbrev Row := Int × Bool
def a : List Row := [(1,false),(0,true),(0,true),(1,true),
                      (0,false),(1,true),(1,false),(0,false)]
def b : List Row := [(1,false),(0,true),(0,false),(1,false),
                      (0,false),(1,true),(1,true),(0,true)]
def arm (xs : List Row) (s : Bool) :=
  (xs.filter (fun x => x.2 == s)).map Prod.fst
def balanced (xs : List Row) (s : Bool) : Bool :=
  (arm xs s).length == 4 && (arm xs s).sum == 2

-- Twelve times observed minus expected. Risk set sizes 4,3,2,1 divide 12.
def score : List Int → Int
  | [] => 0
  | x :: xs => 12*x - (12 * (x + xs.sum)) / (Int.ofNat xs.length + 1) + score xs
def total (xs : List Row) := score (arm xs false) + score (arm xs true)

theorem reversal : a.map Prod.fst = b.map Prod.fst ∧
    balanced a false ∧ balanced a true ∧ balanced b false ∧ balanced b true ∧
    total a = -6 ∧ total b = 12 := by decide

theorem noRecovery : ¬ ∃ f : List Int → Bool, ∀ x : List Row,
    balanced x false → balanced x true →
    (f (x.map Prod.fst) = true ↔ 0 < total x) := by
  rintro ⟨f,h⟩
  obtain ⟨same,ha,ha',hb,hb',sa,sb⟩ := reversal
  have u := h a ha ha'
  have v := h b hb hb'
  rw [same,sa] at u
  rw [sb] at v
  exact (by decide : ¬ (0 : Int) < -6) (u.mp (v.mpr (by decide)))
end SpotFields
